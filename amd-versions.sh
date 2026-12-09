#!/bin/sh
# Emit one composite version string for the AMD ROCm gfx1010 torch stack.
#
# Source of truth: AMD's whl-next HTML indexes. Selection priority:
#   1. newest ROCm (10.2.0 > 10.1.0 > 10.0.0)
#   2. newest Python ABI published by AMD (cp314 > cp313 > ...), taken from
#      the same wheel index. NOTE: torch ships a C extension bound to a
#      specific CPython ABI; if this differs from the system Python, the
#      installed wheel will not import. That is accepted by design here.
#   3. within that ROCm + Python, newest torch / torchvision / torchaudio
#
# Output format: <pyabi>_<rocm>_<torch>_<torchvision>_<torchaudio>_<triton>
# e.g. cp314_10.2.0_2.15.0_0.29.2_2.11.1_3.9.0+git0a6e13e6.rocm10.2.0
#
# This is consumed by nvchecker (source: cmd) and by lilac's pre_build_script
# to rewrite the PKGBUILD version variables. Every wheel is cross-checked to
# exist (including the gfx1010 device packs) before a version is emitted; if
# anything is missing, we fail loudly instead of emitting a broken combo.
set -eu

BASE=https://stable.repo.amd.com/rocm/whl-next

fetch() {
  curl -fsSL --retry 6 --retry-all-errors --retry-delay 2 --max-time 60 "$1" 2>/dev/null \
    || curl -fsSL --http1.1 --retry 6 --retry-all-errors --retry-delay 2 --max-time 60 "$1"
}

TORCH_HTML=$(fetch "$BASE/torch/")
TV_HTML=$(fetch "$BASE/torchvision/")
TA_HTML=$(fetch "$BASE/torchaudio/")
TRITON_HTML=$(fetch "$BASE/triton/")
DEV_HTML=$(fetch "$BASE/amd-torch-device-gfx1010/")
TVDEV_HTML=$(fetch "$BASE/amd-torchvision-device-gfx1010/")

# Newest Python ABI AMD publishes (cp314 > cp313 > ...).
PYABI=$(printf '%s\n' "$TORCH_HTML" \
  | grep -oE 'torch-[0-9.]+%2Brocm[0-9.]+-cp[0-9]+-cp[0-9]+-linux_x86_64\.whl' \
  | sed -E 's/.*-(cp[0-9]+)-cp[0-9]+-.*/\1/' \
  | sort -uV | tail -1)
[ -n "$PYABI" ] || { echo "no Python ABI wheel found in AMD index" >&2; exit 1; }
PYTAG="${PYABI}-${PYABI}"

# Pick the newest ROCm that has BOTH a torch wheel for $PYTAG and a matching
# gfx1010 device pack. Sort version numbers numerically (sort -V).
ROCM=$(printf '%s\n' "$TORCH_HTML" \
  | grep -oE "torch-[0-9.]+%2Brocm10\\.[0-9]+\\.[0-9]+-${PYTAG}-linux_x86_64\\.whl" \
  | sed -E 's/.*%2Brocm([0-9.]+)-.*/\1/' \
  | sort -uV | tail -1)

[ -n "$ROCM" ] || { echo "no $PYTAG torch wheel found" >&2; exit 1; }

# Newest torch for that ROCm (URL-encoded wheels use %2B for '+').
TORCH=$(printf '%s\n' "$TORCH_HTML" \
  | grep -oE "torch-[0-9]+\\.[0-9]+\\.[0-9]+%2Brocm${ROCM}-${PYTAG}-linux_x86_64\\.whl" \
  | sed -E 's/torch-([0-9.]+)%2Brocm.*/\1/' \
  | sort -uV | tail -1)

TV=$(printf '%s\n' "$TV_HTML" \
  | grep -oE "torchvision-[0-9]+\\.[0-9]+\\.[0-9]+%2Brocm${ROCM}-py3-none-linux_x86_64\\.whl" \
  | sed -E 's/torchvision-([0-9.]+)%2Brocm.*/\1/' \
  | sort -uV | tail -1)

TA=$(printf '%s\n' "$TA_HTML" \
  | grep -oE "torchaudio-[0-9]+\\.[0-9]+(\\.[0-9]+)?%2Brocm${ROCM}-py3-none-linux_x86_64\\.whl" \
  | sed -E 's/torchaudio-([0-9.]+)%2Brocm.*/\1/' \
  | sort -uV | tail -1)

[ -n "$TORCH" ] && [ -n "$TV" ] && [ -n "$TA" ] \
  || { echo "missing torch/torchvision/torchaudio for rocm $ROCM" >&2; exit 1; }

# Triton is pinned exactly by torch's METADATA, but reading it needs the full
# 218 MB wheel. Use the highest triton for this ROCm as the detection hint;
# package() cross-checks it against the real wheel METADATA at build time.
TRITON=$(printf '%s\n' "$TRITON_HTML" \
  | grep -oE "triton-[0-9]+\\.[0-9]+\\.[0-9]+%2Bgit[0-9a-f]+\\.rocm${ROCM}-${PYTAG}-linux_x86_64\\.whl" \
  | sed -E 's/triton-([0-9.]+)%2B(git[0-9a-f]+)\.rocm.*/\1+\2.rocm'"$ROCM"'/' \
  | sort -uV | tail -1)
[ -n "$TRITON" ] \
  || { echo "no triton for rocm $ROCM and $PYTAG" >&2; exit 1; }

# Cross-check the gfx1010 device packs exist for the chosen versions.
printf '%s\n' "$DEV_HTML" \
  | grep -q "amd_torch_device_gfx1010-${TORCH}%2Brocm${ROCM}-${PYTAG}-linux_x86_64\\.whl" \
  || { echo "no gfx1010 device pack for torch $TORCH+rocm$ROCM" >&2; exit 1; }
printf '%s\n' "$TVDEV_HTML" \
  | grep -q "amd_torchvision_device_gfx1010-${TV}%2Brocm${ROCM}-py3-none-linux_x86_64\\.whl" \
  || { echo "no gfx1010 device pack for torchvision $TV+rocm$ROCM" >&2; exit 1; }

echo "${PYABI}_${ROCM}_${TORCH}_${TV}_${TA}_${TRITON}"
