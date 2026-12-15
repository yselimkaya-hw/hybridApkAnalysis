#!/usr/bin/env bash
# İzole VM İÇİNDE çalıştırılır (NAT/kurulum fazında; internet gerekir).
# Üretilen imaj: redroid-analysis:11
#   = redroid/redroid:11.0.0-latest
#   + libndk_translation (ARM -> x86_64 çeviri; Madde 1)   [redroid-script ile]
#   + statik x86_64 strace -> /system/bin/strace           [Madde 2; runner bunu container içinde çağırır]
#
# Kullanım:  bash build_redroid_image.sh [--no-ndk]
set -euo pipefail

STRACE_VER="${STRACE_VER:-6.8}"
OUT_TAG="redroid-analysis:11"
WORK="${HOME}/redroid-build"
USE_NDK=1
[[ "${1:-}" == "--no-ndk" ]] && USE_NDK=0

mkdir -p "$WORK"
cd "$WORK"

echo "[1/4] Derleme araçları..."
sudo apt-get update -qq
sudo apt-get install -y -qq build-essential wget git python3-venv lzip xz-utils file >/dev/null

echo "[2/4] Statik strace ${STRACE_VER} derleniyor..."
if [[ ! -x "$WORK/strace" ]]; then
  wget -q "https://github.com/strace/strace/releases/download/v${STRACE_VER}/strace-${STRACE_VER}.tar.xz"
  tar -xf "strace-${STRACE_VER}.tar.xz"
  (
    cd "strace-${STRACE_VER}"
    ./configure --quiet --enable-mpers=no LDFLAGS="-static" >/dev/null
    make -s -j"$(nproc)" >/dev/null
  )
  cp "strace-${STRACE_VER}/src/strace" "$WORK/strace"
  strip "$WORK/strace"
  chmod 0755 "$WORK/strace"
fi
file "$WORK/strace" | grep -q "statically linked" || { echo "[ERROR] strace statik değil" >&2; exit 1; }

BASE="redroid/redroid:11.0.0-latest"
if [[ "$USE_NDK" -eq 1 ]]; then
  echo "[3/4] libndk_translation katmanı (redroid-script)..."
  [[ -d redroid-script ]] || git clone -q https://github.com/ayasa520/redroid-script.git
  (
    cd redroid-script
    python3 -m venv .venv
    .venv/bin/pip install -q -r requirements.txt
    .venv/bin/python redroid.py -a 11.0.0 -n
  )
  # redroid-script, ndk'lı imajı redroid/redroid:11.0.0_ndk benzeri bir etiketle üretir
  BASE=$(docker images --format '{{.Repository}}:{{.Tag}}' | grep -E '^redroid/redroid:11\.0\.0_.*ndk' | head -n1 || true)
  if [[ -z "$BASE" ]]; then
    echo "[ERROR] libndk imajı bulunamadı. 'docker images' çıktısını kontrol edin veya --no-ndk ile deneyin." >&2
    exit 1
  fi
else
  echo "[3/4] libndk atlandı (--no-ndk): yalnızca x86/x86_64/pure-java APK'lar çalışır."
  docker pull -q "$BASE"
fi
echo "      Taban imaj: $BASE"

echo "[4/4] ${OUT_TAG} oluşturuluyor..."
cat > "$WORK/Dockerfile" <<EOF
FROM ${BASE}
COPY strace /system/bin/strace
EOF
docker build -q -t "$OUT_TAG" "$WORK" >/dev/null

echo "[TEST] Duman testi..."
docker rm -f redroid-smoke >/dev/null 2>&1 || true
docker run -d --rm --privileged --name redroid-smoke -p 127.0.0.1:5599:5555 "$OUT_TAG" androidboot.redroid_gpu_mode=guest >/dev/null
BOOT=0
for i in $(seq 1 60); do
  adb connect 127.0.0.1:5599 >/dev/null 2>&1 || true
  if [[ "$(adb -s 127.0.0.1:5599 shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" == "1" ]]; then BOOT=1; break; fi
  sleep 2
done
ABI=$(adb -s 127.0.0.1:5599 shell getprop ro.product.cpu.abilist 2>/dev/null | tr -d '\r' || true)
BRIDGE=$(adb -s 127.0.0.1:5599 shell getprop ro.dalvik.vm.native.bridge 2>/dev/null | tr -d '\r' || true)
STRACE_OK=$(docker exec redroid-smoke /system/bin/strace -V 2>/dev/null | head -n1 || true)
adb disconnect 127.0.0.1:5599 >/dev/null 2>&1 || true
docker rm -f redroid-smoke >/dev/null 2>&1 || true

echo "  boot_completed : $BOOT"
echo "  abilist        : $ABI"
echo "  native.bridge  : $BRIDGE"
echo "  strace         : ${STRACE_OK:-YOK}"
[[ "$BOOT" == "1" && -n "$STRACE_OK" ]] || { echo "[ERROR] Duman testi başarısız" >&2; exit 1; }
echo "[OK] ${OUT_TAG} hazır."
