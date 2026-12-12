# Maintainer: Michał Walenciak <michalwalenciak@gmail.com>
# Contributor: monsoon <monsoon235@users.noreply.aur.archlinux.org>

pkgname=strata-engine-rocm
pkgver=0.2.28
pkgrel=1
pkgdesc='Strata inference engine for AMD GPUs using ROCm/HIP'
arch=('x86_64')
url='https://github.com/Niko1221/Strata'
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
  'hip-runtime-amd'
  'hipblas'
  'rocblas'
)
makedepends=(
  'cmake'
  'ninja'
  'python'
  'rocminfo'
  'rocm-llvm'
)
provides=('strata-engine' 'strata-engine-provider')
options=('!debug' '!lto' '!strip')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('5719b253d42a4deaf642eb0633f4a75a3f8ac929b90d622223eb1a5ced7038cd')

build() {
  local archs="${STRATA_HIP_ARCHS:-}"

  if [[ -z $archs ]]; then
    local supported=' gfx1010 gfx1011 gfx1012 gfx1030 gfx1031 gfx1032 gfx1034 gfx1100 gfx1101 gfx1102 gfx1103 gfx1150 gfx1151 gfx1152 gfx1153 gfx1170 gfx1171 gfx1172 gfx1200 gfx1201 gfx1250 '
    local -a detected compatible ignored
    local arch

    mapfile -t detected < <(
      /opt/rocm/bin/rocminfo 2>/dev/null \
        | awk '/^[[:space:]]*Name:[[:space:]]+gfx[0-9]+/ { print $2 }' \
        | sort -u
    )
    if (( ${#detected[@]} > 0 )); then
      for arch in "${detected[@]}"; do
        if [[ $supported == *" $arch "* ]]; then
          compatible+=("$arch")
        else
          ignored+=("$arch")
        fi
      done

      if (( ${#ignored[@]} > 0 )); then
        warning "Ignoring GPU architectures unsupported by Strata: ${ignored[*]}"
      fi
      if (( ${#compatible[@]} == 0 )); then
        error "No Strata-compatible AMD GPU detected: ${detected[*]}"
        return 1
      fi
      archs="$(IFS=';'; printf '%s' "${compatible[*]}")"
    else
      archs='gfx1100'
      warning 'No AMD GPU detected; defaulting to gfx1100.'
      warning 'Set STRATA_HIP_ARCHS (for example gfx1201) to build for another GPU.'
    fi
  fi
  archs="${archs//,/;}"

  cmake -S "Strata-${pkgver}/engine" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_HIP_ARCHITECTURES="$archs" \
    -DCMAKE_HIP_COMPILER=/opt/rocm/llvm/bin/clang++ \
    -DCMAKE_HIP_FLAGS="-ffile-prefix-map=${srcdir}=/usr/src/${pkgname}-${pkgver}" \
    -DCMAKE_PREFIX_PATH=/opt/rocm \
    -DCMAKE_DISABLE_FIND_PACKAGE_hipblaslt=ON \
    -DCMAKE_SKIP_RPATH=ON \
    -DSTRATA_BUILD_TESTS=OFF \
    -DSTRATA_ENABLE_CUDA=OFF \
    -DSTRATA_ENABLE_HIP=ON

  cmake --build build --target strata strata-device
  printf '%s\n' "$archs" > build/STRATA_HIP_ARCHITECTURES
}

package() {
  local archs component_dir component_version

  archs=$(<build/STRATA_HIP_ARCHITECTURES)
  component_version=$(
    sed -nE 's/^project\(strata VERSION ([0-9]+(\.[0-9]+)+) .*/\1/p' \
      "Strata-${pkgver}/engine/CMakeLists.txt"
  )
  if [[ -z $component_version ]]; then
    error 'Could not determine the Strata engine component version.'
    return 1
  fi
  component_dir="$pkgdir/usr/lib/strata/components/engine/${component_version}-linux-x86_64-hip"

  install -Dm755 build/strata "$component_dir/strata"
  install -Dm755 build/strata-device "$component_dir/strata-device"

  # The manifest must hash the final files; makepkg must not strip them again.
  strip --strip-unneeded "$component_dir/strata" "$component_dir/strata-device"

  python - "$component_dir" "$component_version" "$archs" "v${pkgver}-arch${pkgrel}-rocm" <<'PY'
import hashlib
import json
import sys
from pathlib import Path

component_dir = Path(sys.argv[1])
version = sys.argv[2]
archs = [arch for arch in sys.argv[3].replace(",", ";").split(";") if arch]
build_id = sys.argv[4]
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
    "backend": "hip",
    "archs": archs,
    "min_driver": {},
    "build_id": build_id,
    "entrypoint": "strata",
    "files": files,
    "notes": "Arch Linux system ROCm build; text-only engine",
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
