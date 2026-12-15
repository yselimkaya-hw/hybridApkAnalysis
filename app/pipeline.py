"""Canlı tek-APK analiz boru hattı (Streamlit'ten bağımsız, test edilebilir).

Eğitim verisini üreten scriptlerin aynı fonksiyonlarını kullanır (Madde 6):
  01_inventory_validate.inspect_single_apk  -> envanter / ABI / paket bilgisi
  02_static_extract.extract_static_features -> statik öznitelikler
  03_dynamic_runner.py --single-apk          -> izole VM içinde 180 sn Redroid koşumu
  04_parse_and_merge.parse_dynamic_row       -> logcat/strace öznitelikleri (NaN kuralı)
  models/model.joblib + feature_schema.json  -> şema hizalama + tahmin + SHAP
"""

from __future__ import annotations

import importlib.util
import json
import math
import shlex
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from types import ModuleType
from typing import Any, Callable

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
MODEL_PATH = PROJECT_ROOT / "models" / "model.joblib"
SCHEMA_PATH = PROJECT_ROOT / "models" / "feature_schema.json"
UPLOAD_DIR = PROJECT_ROOT / "data" / "live_uploads"
LIVE_LOGS_DIR = PROJECT_ROOT / "data" / "live_logs"
VM_WORKDIR = "~/sandbox_work"

STATUS_SUCCESS = "SUCCESS"
STATUS_PARTIAL = "PARTIAL"
STATUS_FAILED = "FAILED"
STATUS_SKIPPED = "SKIPPED"

Progress = Callable[[str], None]


def _load_script(name: str) -> ModuleType:
    """Import a numbered script (e.g. 02_static_extract.py) as a module."""
    path = SCRIPTS_DIR / f"{name}.py"
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


inventory_mod = _load_script("01_inventory_validate")
static_mod = _load_script("02_static_extract")
parse_mod = _load_script("04_parse_and_merge")


@dataclass
class VMConfig:
    ip: str
    user: str
    duration_sec: int = 180
    ssh_timeout: int = 8


@dataclass
class AnalysisResult:
    sha256: str = ""
    file_name: str = ""
    inventory: dict[str, Any] = field(default_factory=dict)
    static_row: dict[str, Any] = field(default_factory=dict)
    static_status: str = STATUS_FAILED
    static_error: str = ""
    dynamic_record: dict[str, Any] = field(default_factory=dict)
    dynamic_row: dict[str, Any] = field(default_factory=dict)
    dynamic_status: str = STATUS_SKIPPED
    dynamic_error: str = ""
    overall_status: str = STATUS_FAILED
    overall_reasons: list[str] = field(default_factory=list)
    prediction: str | None = None
    probabilities: dict[str, float] = field(default_factory=dict)
    missing_feature_ratio: float | None = None
    shap_top: list[dict[str, Any]] = field(default_factory=list)

    def to_report(self) -> dict[str, Any]:
        return {
            "sha256": self.sha256,
            "file_name": self.file_name,
            "package_name": self.inventory.get("package_name", ""),
            "overall_status": self.overall_status,
            "overall_reasons": self.overall_reasons,
            "prediction": self.prediction,
            "probabilities": self.probabilities,
            "missing_feature_ratio": self.missing_feature_ratio,
            "static_status": self.static_status,
            "static_error": self.static_error,
            "dynamic_status": self.dynamic_status,
            "dynamic_error": self.dynamic_error,
            "dynamic_run": self.dynamic_record,
            "shap_top_features": self.shap_top,
            "inventory": self.inventory,
        }


# --------------------------------------------------------------------------- #
# 1) Upload + inventory + static
# --------------------------------------------------------------------------- #
def save_upload(file_name: str, data: bytes) -> tuple[Path, str]:
    """Store uploaded bytes as data/live_uploads/<sha256>.apk."""
    import hashlib

    sha = hashlib.sha256(data).hexdigest()
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    path = UPLOAD_DIR / f"{sha}.apk"
    if not path.exists():
        path.write_bytes(data)
    return path, sha


def run_inventory(apk_path: Path) -> dict[str, Any]:
    return inventory_mod.inspect_single_apk(("Unknown", str(apk_path)))


def run_static(apk_path: Path, sha256: str) -> dict[str, Any]:
    return static_mod.extract_static_features(apk_path, sha256=sha256, label="Unknown")


# --------------------------------------------------------------------------- #
# 2) Dynamic analysis inside the isolated VM
# --------------------------------------------------------------------------- #
def _ssh_base(cfg: VMConfig) -> list[str]:
    return ["-o", "BatchMode=yes", "-o", f"ConnectTimeout={cfg.ssh_timeout}"]


def _ssh(cfg: VMConfig, remote_cmd: str, timeout: float) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["ssh", *_ssh_base(cfg), f"{cfg.user}@{cfg.ip}", remote_cmd],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        errors="replace",
        timeout=timeout,
    )


def _scp(cfg: VMConfig, src: str, dst: str, timeout: float = 300.0) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["scp", "-q", *_ssh_base(cfg), src, dst],
        stdin=subprocess.DEVNULL,
        capture_output=True,
        text=True,
        errors="replace",
        timeout=timeout,
    )


def check_vm(cfg: VMConfig) -> tuple[bool, str]:
    """Verify SSH access plus binder + docker inside the VM."""
    if not cfg.ip or not cfg.user:
        return False, "VM IP / kullanıcı girilmedi"
    if shutil.which("ssh") is None:
        return False, "ssh istemcisi bulunamadı"
    try:
        res = _ssh(cfg, "grep -q binder /proc/filesystems && docker info >/dev/null 2>&1 && echo VM_OK", timeout=30)
    except subprocess.TimeoutExpired:
        return False, "SSH zaman aşımı"
    if "VM_OK" in res.stdout:
        return True, "VM hazır (binder + docker)"
    err = (res.stderr or res.stdout).strip().splitlines()
    return False, err[-1] if err else "VM'de binder veya docker erişimi yok"


def extract_json_object(text: str) -> dict[str, Any] | None:
    """Pull the JSON object printed by 03_dynamic_runner --single-apk out of mixed stdout."""
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        return None
    try:
        obj = json.loads(text[start : end + 1])
    except json.JSONDecodeError:
        return None
    return obj if isinstance(obj, dict) else None


def run_dynamic_in_vm(
    cfg: VMConfig,
    apk_path: Path,
    sha256: str,
    package_name: str,
    main_activity: str,
    progress: Progress | None = None,
) -> dict[str, Any]:
    """Copy runner + APK to VM, run a single clean 180 s Redroid analysis, pull logs back."""
    say = progress or (lambda _msg: None)
    q = shlex.quote
    remote_apk = f"{VM_WORKDIR}/live/{sha256}.apk"
    remote_logs = f"{VM_WORKDIR}/live_logs"
    target = f"{cfg.user}@{cfg.ip}"

    say("VM çalışma klasörü hazırlanıyor...")
    _ssh(cfg, f"mkdir -p {VM_WORKDIR}/live {remote_logs}", timeout=30)

    say("Runner ve APK izole VM'e kopyalanıyor...")
    for src, dst in (
        (str(SCRIPTS_DIR / "03_dynamic_runner.py"), f"{target}:{VM_WORKDIR}/03_dynamic_runner.py"),
        (str(apk_path), f"{target}:{remote_apk}"),
    ):
        res = _scp(cfg, src, dst)
        if res.returncode != 0:
            return {"status": STATUS_FAILED, "error_reason": f"scp_failed: {res.stderr.strip()[:200]}"}

    say(f"Redroid temiz container'da {cfg.duration_sec} sn dinamik analiz çalışıyor...")
    remote_cmd = " ".join(
        [
            "python3",
            f"{VM_WORKDIR}/03_dynamic_runner.py",
            "--single-apk", remote_apk,
            "--single-package", q(package_name),
            "--single-sha256", q(sha256),
            "--single-main-activity", q(main_activity or ""),
            "--logs-dir", remote_logs,
            "--duration", str(int(cfg.duration_sec)),
        ]
    )
    try:
        res = _ssh(cfg, remote_cmd, timeout=cfg.duration_sec + 420)
    except subprocess.TimeoutExpired:
        return {"status": STATUS_FAILED, "error_reason": "vm_runner_timeout"}

    record = extract_json_object(res.stdout)
    if record is None:
        tail = (res.stderr or res.stdout).strip().splitlines()[-1:] or ["no_output"]
        return {"status": STATUS_FAILED, "error_reason": f"vm_runner_bad_output: {tail[0][:200]}"}

    say("Loglar VM'den geri alınıyor...")
    LIVE_LOGS_DIR.mkdir(parents=True, exist_ok=True)
    for suffix in ("_logcat.txt", "_strace.log", "_launchfail.txt"):
        _scp(cfg, f"{target}:{remote_logs}/{sha256}{suffix}", str(LIVE_LOGS_DIR / f"{sha256}{suffix}"))
    return record


def parse_dynamic(sha256: str, record: dict[str, Any]) -> dict[str, Any]:
    """Apply the exact training-time parser (NaN discipline included)."""
    manifest_row = {k: "" if v is None else str(v) for k, v in record.items()}
    return parse_mod.parse_dynamic_row(
        sha256=sha256,
        label="Unknown",
        manifest_row=manifest_row,
        logs_dir=LIVE_LOGS_DIR,
    )


# --------------------------------------------------------------------------- #
# 3) Schema alignment, prediction, SHAP
# --------------------------------------------------------------------------- #
def load_model_bundle() -> tuple[dict[str, Any], dict[str, Any]]:
    import joblib

    bundle = joblib.load(MODEL_PATH)
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    return bundle, schema


def _to_float(value: Any) -> float:
    if value is None or value == "":
        return math.nan
    if isinstance(value, bool):
        return float(value)
    try:
        return float(value)
    except (TypeError, ValueError):
        if str(value).strip().lower() in ("true", "false"):
            return 1.0 if str(value).strip().lower() == "true" else 0.0
        return math.nan


def align_features(feature_columns: list[str], *rows: dict[str, Any]):
    """Build a single-row DataFrame in the exact training column order (unmeasured -> NaN)."""
    import pandas as pd

    merged: dict[str, Any] = {}
    for row in rows:
        merged.update(row or {})
    values = {col: _to_float(merged.get(col, "")) for col in feature_columns}
    return pd.DataFrame([values], columns=feature_columns)


def predict(bundle: dict[str, Any], X) -> tuple[str, dict[str, float]]:
    model = bundle["model"]
    classes = list(bundle["classes"])
    proba = model.predict_proba(X)[0]
    probs = {cls: round(float(p), 4) for cls, p in zip(classes, proba)}
    return max(probs, key=probs.get), probs


def explain_local(bundle: dict[str, Any], X, predicted: str, top_k: int = 12) -> list[dict[str, Any]]:
    """Per-APK SHAP contributions toward the predicted class."""
    import numpy as np
    import shap

    model = bundle["model"]
    classes = list(bundle["classes"])
    cls_idx = classes.index(predicted)

    if hasattr(model, "named_steps"):
        imputer = model.named_steps["imputer"]
        clf = model.named_steps["clf"]
        X_eval = imputer.transform(X)
        names = list(imputer.get_feature_names_out(X.columns))
    else:
        clf = model
        X_eval = X.values
        names = list(X.columns)

    sv = shap.TreeExplainer(clf).shap_values(X_eval)
    if isinstance(sv, list):
        contrib = np.asarray(sv[cls_idx])[0]
    else:
        arr = np.asarray(sv)
        contrib = arr[0, :, cls_idx] if arr.ndim == 3 else arr[0]

    raw = X.iloc[0].to_dict()
    order = np.argsort(-np.abs(contrib))[:top_k]
    out = []
    for i in order:
        name = names[i]
        out.append(
            {
                "feature": name,
                "value": (
                    "ölçülemedi (NaN)"
                    if isinstance(raw.get(name), float) and math.isnan(raw[name])
                    else raw.get(name, "eksiklik göstergesi")
                ),
                "shap": round(float(contrib[i]), 4),
                "direction": "artırıyor" if contrib[i] > 0 else "azaltıyor",
            }
        )
    return out


# --------------------------------------------------------------------------- #
# 4) Orchestration + status (Madde 7 / 12)
# --------------------------------------------------------------------------- #
def decide_overall_status(res: AnalysisResult) -> None:
    reasons: list[str] = []
    if res.static_status != STATUS_SUCCESS:
        reasons.append(f"Statik: {res.static_status} {res.static_error}".strip())
    if res.dynamic_status != STATUS_SUCCESS:
        reasons.append(f"Dinamik: {res.dynamic_status} {res.dynamic_error}".strip())

    if res.static_status == STATUS_SUCCESS and res.dynamic_status == STATUS_SUCCESS:
        res.overall_status = STATUS_SUCCESS
    elif res.static_status == STATUS_FAILED and res.dynamic_status in (STATUS_FAILED, STATUS_SKIPPED):
        res.overall_status = STATUS_FAILED
    else:
        res.overall_status = STATUS_PARTIAL
    res.overall_reasons = reasons


def analyze_apk(
    file_name: str,
    data: bytes,
    vm_cfg: VMConfig | None,
    progress: Progress | None = None,
) -> AnalysisResult:
    say = progress or (lambda _msg: None)
    res = AnalysisResult(file_name=file_name)

    apk_path, res.sha256 = save_upload(file_name, data)

    say("Envanter ve ABI kontrolü (01)...")
    res.inventory = run_inventory(apk_path)

    say("Statik analiz - Androguard (02)...")
    res.static_row = run_static(apk_path, res.sha256)
    res.static_status = res.static_row.get("static_status", STATUS_FAILED)
    res.static_error = res.static_row.get("static_error_reason", "")

    pkg = res.inventory.get("package_name", "")
    if vm_cfg is None:
        res.dynamic_status = STATUS_SKIPPED
        res.dynamic_error = "dinamik analiz kapalı"
    elif not res.inventory.get("is_valid") or not pkg:
        res.dynamic_status = STATUS_FAILED
        res.dynamic_error = f"geçersiz APK: {res.inventory.get('error_reason', '')}"
    elif not res.inventory.get("abi_compat_arm_bridge"):
        res.dynamic_status = STATUS_FAILED
        res.dynamic_error = f"ABI uyumsuz: {res.inventory.get('abis', '')}"
    else:
        ok, msg = check_vm(vm_cfg)
        if not ok:
            res.dynamic_status = STATUS_FAILED
            res.dynamic_error = f"VM erişilemedi: {msg}"
        else:
            res.dynamic_record = run_dynamic_in_vm(
                vm_cfg, apk_path, res.sha256, pkg, res.inventory.get("main_activity", ""), progress
            )
            res.dynamic_status = res.dynamic_record.get("status", STATUS_FAILED)
            res.dynamic_error = res.dynamic_record.get("error_reason", "")

    if res.dynamic_record:
        say("Log parser (04) ve şema hizalama...")
        res.dynamic_row = parse_dynamic(res.sha256, res.dynamic_record)

    decide_overall_status(res)
    if res.overall_status == STATUS_FAILED:
        say("Analiz başarısız; tahmin üretilmedi.")
        return res

    say("Model tahmini ve SHAP açıklaması...")
    bundle, _schema = load_model_bundle()
    X = align_features(list(bundle["feature_columns"]), res.static_row, res.dynamic_row)
    res.missing_feature_ratio = round(float(X.isna().mean(axis=1).iloc[0]), 3)
    res.prediction, res.probabilities = predict(bundle, X)
    try:
        res.shap_top = explain_local(bundle, X, res.prediction)
    except Exception as exc:  # noqa: BLE001
        res.shap_top = [{"feature": "SHAP hesaplanamadı", "value": str(exc), "shap": 0.0, "direction": ""}]
    say("Tamamlandı.")
    return res
