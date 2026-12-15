#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_NAME="redroid-sandbox"
VM_USER="${VM_USER:-$USER}"
VM_IP=""
MODE=""
WORKERS=4
IMAGE="${REDROID_IMAGE:-redroid-analysis:11}"
DURATION=180
TARGET_PER_CLASS=""
PULL_ONLY=0
DETACH=0
STATUS_ONLY=0
# Remote run dir (inside VM) and local output dir; --duration-study switches both
REMOTE_RUN_DIR="~/sandbox_work"
LOCAL_OUT_DIR="${PROJECT_ROOT}/data"

usage() {
  cat <<EOF
Usage: $(basename "$0") (--pilot | --full | --duration-study | --pull-only | --status) [options]

Modes:
  --pilot               Run 10-APK pilot using data/pilot_inventory.csv (target 2/class)
  --full                Run full dataset using data/inventory.csv (default target 200/class)
  --duration-study      300 s run on data/duration_study_inventory.csv (10/class) into data/duration_study/
                        (prepare first: python3 scripts/08_duration_study.py prepare)
  --pull-only           Only pull dynamic_logs, dynamic_runs.db, and manifest back from VM
                        (combine with --duration-study to pull that run)

Options:
  --vm-ip IP            VM IP address (default: auto-detect via virsh, fallback 192.168.120.20)
  --vm-user USER        VM SSH username (default: $VM_USER env or current user)
  --workers N           Parallel Redroid containers inside VM (default: 4)
  --duration SEC        Dynamic observation seconds per APK (default: 180)
  --target-per-class N  Override SUCCESS target per class
  --detach              Start the runner inside the VM with nohup and return immediately
                        (survives SSH drops / host session end; resumable). Pull later with --pull-only.
  --status              Show whether the detached runner is alive, per-class status counts and log tail
                        (combine with --duration-study for that run)
  --image IMAGE         Redroid image inside VM (default: redroid-analysis:11 = Redroid 11 + libndk + static strace)
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --pilot) MODE="pilot"; shift ;;
    --full) MODE="full"; shift ;;
    --duration-study) MODE="duration"; shift ;;
    --pull-only) PULL_ONLY=1; shift ;;
    --detach) DETACH=1; shift ;;
    --status) STATUS_ONLY=1; shift ;;
    --vm-ip) VM_IP="$2"; shift 2 ;;
    --vm-user) VM_USER="$2"; shift 2 ;;
    --workers) WORKERS="$2"; shift 2 ;;
    --image) IMAGE="$2"; shift 2 ;;
    --duration) DURATION="$2"; shift 2 ;;
    --target-per-class) TARGET_PER_CLASS="$2"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) echo "[ERROR] Unknown option: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ "$PULL_ONLY" -eq 0 && "$STATUS_ONLY" -eq 0 && -z "$MODE" ]]; then
  echo "[ERROR] Specify --pilot, --full, --duration-study, --pull-only or --status." >&2
  usage
  exit 1
fi

if [[ "$MODE" == "duration" ]]; then
  REMOTE_RUN_DIR="~/sandbox_work/duration_study"
  LOCAL_OUT_DIR="${PROJECT_ROOT}/data/duration_study"
fi

if [[ -z "$VM_IP" ]]; then
  VM_IP=$(virsh -c qemu:///system domifaddr "$VM_NAME" 2>/dev/null | grep -oE '192\.168\.[0-9]+\.[0-9]+' | head -n 1 || true)
  if [[ -z "$VM_IP" ]]; then
    VM_IP="192.168.120.20"
  fi
fi

echo "[INFO] Target VM: ${VM_USER}@${VM_IP}"

if ! ssh -o ConnectTimeout=5 "${VM_USER}@${VM_IP}" "echo SSH_OK >/dev/null"; then
  echo "[ERROR] Cannot reach ${VM_USER}@${VM_IP} via SSH." >&2
  echo "Start the VM first: virsh -c qemu:///system start ${VM_NAME}" >&2
  exit 1
fi

pull_results() {
  echo "[INFO] Pulling dynamic logs and run state back to ${LOCAL_OUT_DIR}/..."
  mkdir -p "${LOCAL_OUT_DIR}/dynamic_logs"
  if command -v rsync >/dev/null 2>&1 && ssh "${VM_USER}@${VM_IP}" "command -v rsync >/dev/null 2>&1"; then
    rsync -av "${VM_USER}@${VM_IP}:${REMOTE_RUN_DIR}/dynamic_logs/" "${LOCAL_OUT_DIR}/dynamic_logs/"
    rsync -av "${VM_USER}@${VM_IP}:${REMOTE_RUN_DIR}/dynamic_run_manifest.csv" "${LOCAL_OUT_DIR}/" || true
    rsync -av "${VM_USER}@${VM_IP}:${REMOTE_RUN_DIR}/dynamic_runs.db" "${LOCAL_OUT_DIR}/" || true
  else
    scp -r "${VM_USER}@${VM_IP}:${REMOTE_RUN_DIR}/dynamic_logs/." "${LOCAL_OUT_DIR}/dynamic_logs/" || true
    scp "${VM_USER}@${VM_IP}:${REMOTE_RUN_DIR}/dynamic_run_manifest.csv" "${LOCAL_OUT_DIR}/" || true
    scp "${VM_USER}@${VM_IP}:${REMOTE_RUN_DIR}/dynamic_runs.db" "${LOCAL_OUT_DIR}/" || true
  fi
  echo "[OK] Results synced to ${LOCAL_OUT_DIR}/"
}

if [[ "$PULL_ONLY" -eq 1 ]]; then
  pull_results
  exit 0
fi

if [[ "$STATUS_ONLY" -eq 1 ]]; then
  ssh "${VM_USER}@${VM_IP}" "
    PID=\$(cat ${REMOTE_RUN_DIR}/runner.pid 2>/dev/null || true)
    if [ -n \"\$PID\" ] && kill -0 \"\$PID\" 2>/dev/null; then echo \"[RUNNER] ÇALIŞIYOR (pid \$PID)\"; else echo '[RUNNER] çalışmıyor'; fi
    echo \"[CONTAINERS] \$(docker ps -q --filter name=redroid-slot | wc -l) aktif\"
    python3 - ${REMOTE_RUN_DIR}/dynamic_runs.db <<'PY'
import os, sqlite3, sys
db = os.path.expanduser(sys.argv[1])
if not os.path.exists(db):
    print('[DB] henüz yok'); raise SystemExit
rows = sqlite3.connect(db).execute('SELECT label, status, COUNT(*) FROM dynamic_runs GROUP BY label, status').fetchall()
agg = {}
for label, status, n in rows:
    agg.setdefault(label, {})[status] = n
total = sum(n for *_, n in rows)
print(f'[DB] toplam {total} koşum')
for label in sorted(agg):
    d = agg[label]
    print(f'  {label:<9} SUCCESS={d.get(\"SUCCESS\",0):<4} PARTIAL={d.get(\"PARTIAL\",0):<4} FAILED={d.get(\"FAILED\",0)}')
PY
    echo '[LOG] son satırlar:'; tail -n 5 ${REMOTE_RUN_DIR}/runner.log 2>/dev/null || true
  "
  exit 0
fi

# Verify binder_linux and docker inside VM
if ! ssh "${VM_USER}@${VM_IP}" "grep -q binder /proc/filesystems && docker info >/dev/null 2>&1"; then
  echo "[ERROR] VM is missing binder_linux or Docker access." >&2
  echo "Inside VM check: sudo modprobe binder_linux devices=\"binder,hwbinder,vndbinder\" && groups" >&2
  exit 1
fi

if [[ "$MODE" == "pilot" ]]; then
  INV_CSV="${PROJECT_ROOT}/data/pilot_inventory.csv"
  TARGET_PER_CLASS="${TARGET_PER_CLASS:-2}"
elif [[ "$MODE" == "duration" ]]; then
  INV_CSV="${PROJECT_ROOT}/data/duration_study_inventory.csv"
  TARGET_PER_CLASS="${TARGET_PER_CLASS:-10}"
  DURATION=300
else
  INV_CSV="${PROJECT_ROOT}/data/inventory.csv"
  TARGET_PER_CLASS="${TARGET_PER_CLASS:-200}"
fi

if [[ ! -f "$INV_CSV" ]]; then
  echo "[ERROR] Inventory CSV not found: $INV_CSV" >&2
  exit 1
fi

FILES_LIST=$(mktemp)
trap 'rm -f "$FILES_LIST"' EXIT

python3 - "$INV_CSV" "$FILES_LIST" <<'PY'
import csv, sys
inv_csv, out_list = sys.argv[1], sys.argv[2]
paths = []
with open(inv_csv, "r", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row.get("is_valid") == "True" and row.get("is_duplicate_sha256") != "True" and row.get("has_label_conflict") != "True":
            paths.append(row["file_path"])
with open(out_list, "w", encoding="utf-8") as out:
    out.write("\n".join(paths) + "\n")
print(f"[INFO] Prepared {len(paths)} APK paths for transfer.")
PY

ssh "${VM_USER}@${VM_IP}" "mkdir -p ~/sandbox_work ${REMOTE_RUN_DIR}/dynamic_logs"
scp "${PROJECT_ROOT}/scripts/03_dynamic_runner.py" "${VM_USER}@${VM_IP}:~/sandbox_work/03_dynamic_runner.py"
scp "$INV_CSV" "${VM_USER}@${VM_IP}:${REMOTE_RUN_DIR}/inventory.csv"

echo "[INFO] Syncing APKs to VM..."
if command -v rsync >/dev/null 2>&1 && ssh "${VM_USER}@${VM_IP}" "command -v rsync >/dev/null 2>&1"; then
  rsync -av --files-from="$FILES_LIST" "${PROJECT_ROOT}/" "${VM_USER}@${VM_IP}:~/sandbox_work/"
else
  tar -C "${PROJECT_ROOT}" -T "$FILES_LIST" -cf - | ssh "${VM_USER}@${VM_IP}" "tar -C ~/sandbox_work -xf -"
fi

RUNNER_CMD="python3 ~/sandbox_work/03_dynamic_runner.py \
  --inventory-csv ${REMOTE_RUN_DIR}/inventory.csv \
  --apks-root ~/sandbox_work \
  --logs-dir ${REMOTE_RUN_DIR}/dynamic_logs \
  --state-db ${REMOTE_RUN_DIR}/dynamic_runs.db \
  --manifest-csv ${REMOTE_RUN_DIR}/dynamic_run_manifest.csv \
  --workers ${WORKERS} \
  --image ${IMAGE} \
  --duration ${DURATION} \
  --target-per-class ${TARGET_PER_CLASS}"

echo "[INFO] Starting 03_dynamic_runner.py inside isolated VM (mode=${MODE}, workers=${WORKERS}, duration=${DURATION}s, target=${TARGET_PER_CLASS}/class, image=${IMAGE}, detach=${DETACH})..."
if [[ "$DETACH" -eq 1 ]]; then
  ssh "${VM_USER}@${VM_IP}" "
    PID=\$(cat ${REMOTE_RUN_DIR}/runner.pid 2>/dev/null || true)
    if [ -n \"\$PID\" ] && kill -0 \"\$PID\" 2>/dev/null; then echo \"[ERROR] Runner zaten çalışıyor (pid \$PID)\" >&2; exit 1; fi
    nohup ${RUNNER_CMD} >> ${REMOTE_RUN_DIR}/runner.log 2>&1 < /dev/null &
    echo \$! > ${REMOTE_RUN_DIR}/runner.pid
    echo \"[OK] Runner arka planda başladı (pid \$!). İzleme: $(basename "$0") --status ; sonuçlar: --pull-only\"
  "
  exit 0
fi

ssh "${VM_USER}@${VM_IP}" "${RUNNER_CMD}"

pull_results
