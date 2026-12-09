#!/bin/sh
# Emit the newest ROCm version on AMD's whl-next index for which ALL four
# artifacts this PKGBUILD needs exist (rocm meta tarball + core/libraries/
# gfx1012-device wheels). Fails loudly if any is missing so we never emit a
# broken combo. Consumed by nvchecker (source: cmd) and mirrored in the
# PKGBUILD's _rocmver/pkgver by lilac's pre_build_script.
set -eu

BASE='https://stable.repo.amd.com/rocm/core/whl-next'
# whl-next sometimes serves 301 from /rocm/whl-next/*; follow redirects.
fetch() {
  curl -fsSL --retry 6 --retry-all-errors --retry-delay 2 --max-time 60 "$1" 2>/dev/null \
    || curl -fsSL --http1.1 --retry 6 --retry-all-errors --retry-delay 2 --max-time 60 "$1"
}

ROOT_HTML=$(fetch "$BASE/rocm/")
CORE_HTML=$(fetch "$BASE/rocm-sdk-core/")
LIB_HTML=$(fetch "$BASE/rocm-sdk-libraries/")
DEV_HTML=$(fetch "$BASE/rocm-sdk-device-gfx1012/")

# Newest rocm-X.Y.Z.tar.gz, numeric sort.
ROCM=$(printf '%s\n' "$ROOT_HTML" \
  | grep -oE 'rocm-[0-9]+\.[0-9]+\.[0-9]+\.tar\.gz' \
  | sed -E 's/^rocm-([0-9.]+)\.tar\.gz$/\1/' \
  | sort -uV | tail -1)
[ -n "$ROCM" ] || { echo 'no rocm tarball found in AMD index' >&2; exit 1; }

# Cross-check every artifact for that version.
printf '%s\n' "$ROOT_HTML"   | grep -q "rocm-${ROCM}.tar.gz" || { echo "missing rocm-${ROCM}.tar.gz" >&2; exit 1; }
printf '%s\n' "$CORE_HTML"   | grep -q "rocm_sdk_core-${ROCM}-py3-none-linux_x86_64.whl" || { echo "missing rocm_sdk_core-${ROCM}" >&2; exit 1; }
printf '%s\n' "$LIB_HTML"    | grep -q "rocm_sdk_libraries-${ROCM}-py3-none-linux_x86_64.whl" || { echo "missing rocm_sdk_libraries-${ROCM}" >&2; exit 1; }
printf '%s\n' "$DEV_HTML"    | grep -q "rocm_sdk_device_gfx1012-${ROCM}-py3-none-linux_x86_64.whl" || { echo "missing rocm_sdk_device_gfx1012-${ROCM}" >&2; exit 1; }

printf '%s\n' "$ROCM"
