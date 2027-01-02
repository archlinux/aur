# Maintainer: Michał Walenciak <michalwalenciak@gmail.com>
# Contributor: monsoon <monsoon235@users.noreply.aur.archlinux.org>

pkgname=strata-engine-cuda
pkgver=0.2.49
pkgrel=1
pkgdesc='Strata inference engine for NVIDIA GPUs using CUDA'
arch=('x86_64')
url='https://github.com/Niko1221/Strata'
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
  'cuda>=13.5'
  'nvidia-utils>=620.85.02'
)
makedepends=(
  'cmake'
  'ninja'
  'python'
)
provides=('strata-engine' 'strata-engine-provider')
options=('!debug' '!lto' '!strip')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('16e98121bf2b79ae43bba3248af536bc3b7273f859d7c4a2ecff39e6b7890042')

# Upstream's CUDA 13 targets plus sm_80 for Ampere data-center cards.
_cuda_archs=(75 80 86 89 120)

build() {
  local arch
  local -a archs=()

  for arch in "${_cuda_archs[@]}"; do
    archs+=("${arch}-real")
  done
  archs+=("${_cuda_archs[-1]}-virtual")

  # Compile the architectures of one file in parallel: the largest kernels take
  # several minutes per architecture.
  cmake -S "Strata-${pkgver}/engine" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_CUDA_COMPILER=/opt/cuda/bin/nvcc \
    -DCUDAToolkit_ROOT=/opt/cuda \
    "-DCMAKE_CUDA_ARCHITECTURES=$(IFS=';'; printf '%s' "${archs[*]}")" \
    "-DCMAKE_CUDA_FLAGS=${CUDAFLAGS:-} --threads=${#_cuda_archs[@]}" \
    -DCMAKE_SKIP_RPATH=ON \
    -DSTRATA_BUILD_TESTS=OFF \
    -DSTRATA_ENABLE_CUDA=ON \
    -DSTRATA_ENABLE_HIP=OFF \
    -DSTRATA_NATIVE_EXPERTS=ON \
    -DSTRATA_PORTABLE=ON

  cmake --build build --target strata strata-device
}

package() {
  local component_dir component_version

  component_version=$(
    sed -nE 's/^project\(strata VERSION ([0-9]+(\.[0-9]+)+) .*/\1/p' \
      "Strata-${pkgver}/engine/CMakeLists.txt"
  )
  if [[ -z $component_version ]]; then
    error 'Could not determine the Strata engine component version.'
    return 1
  fi
  component_dir="$pkgdir/usr/lib/strata/components/engine/${component_version}-linux-x86_64-cuda-cuda13"

  install -Dm755 build/strata "$component_dir/strata"
  install -Dm755 build/strata-device "$component_dir/strata-device"

  # The manifest must hash the final files; makepkg must not strip them again.
  strip --strip-unneeded "$component_dir/strata" "$component_dir/strata-device"

  python - "$component_dir" "$component_version" "v${pkgver}-arch${pkgrel}-cuda" "${_cuda_archs[@]}" <<'PY'
import hashlib
import json
import sys
from pathlib import Path

component_dir = Path(sys.argv[1])
version = sys.argv[2]
build_id = sys.argv[3]
archs = sys.argv[4:]
files = []

for name in ("strata", "strata-device"):
    path = component_dir / name
    files.append({
        "path": name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "bytes": path.stat().st_size,
    })

manifest = {
    "schema_version": 2,
    "id": "strata-engine",
    "name": "strata-engine",
    "version": version,
    "platform": "linux-x86_64",
    "backend": "cuda",
    "variant": "cuda13",
    "archs": [f"sm_{arch}" for arch in archs] + [f"compute_{archs[-1]}"],
    "min_driver": {"nvidia": "620.85.02"},
    "build_id": build_id,
    "entrypoint": "strata",
    "files": files,
    "notes": "Arch Linux system CUDA build; text-only engine",
    "signature": None,
}
(component_dir / "engine-component.json").write_text(
    json.dumps(manifest, indent=2, sort_keys=True) + "\n",
    encoding="utf-8",
)
PY

  PYTHONPATH="$srcdir/Strata-${pkgver}/terminal" \
    python - "$component_dir" <<'PY'
import sys
from pathlib import Path

from strata_control import engine_component

component = engine_component.read_manifest_any(Path(sys.argv[1]))
engine_component.verify(component, full=True)
PY

  install -Dm644 "Strata-${pkgver}/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
