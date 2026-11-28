# Maintainer: Michał Walenciak <michalwalenciak@gmail.com>
# Contributor: monsoon <monsoon235@users.noreply.aur.archlinux.org>

pkgname=strata-rocm
pkgver=0.2.23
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
  'hipblaslt'
  'rocblas'
)
makedepends=(
  'cmake'
  'ninja'
  'rocminfo'
  'rocm-llvm'
)
provides=('strata')
conflicts=('strata')
options=('!debug' '!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ac6d3a0324f7666d41542cf68605cec571bc7220e8be8038588189751425de04')

build() {
  local archs="${STRATA_HIP_ARCHS:-}"

  if [[ -z $archs ]]; then
    mapfile -t detected < <(
      /opt/rocm/bin/rocminfo 2>/dev/null \
        | awk '/^[[:space:]]*Name:[[:space:]]+gfx[0-9]+/ { print $2 }' \
        | sort -u
    )
    if (( ${#detected[@]} > 0 )); then
      archs="$(IFS=';'; printf '%s' "${detected[*]}")"
    else
      archs='gfx1100'
      warning 'No AMD GPU detected; defaulting to gfx1100.'
      warning 'Set STRATA_HIP_ARCHS (for example gfx1201) to build for another GPU.'
    fi
  fi
  archs="${archs//,/;}"

  local jobs="${STRATA_BUILD_JOBS:-$(nproc)}"
  local cmake_prefix_path="${STRATA_CMAKE_PREFIX_PATH:-/opt/rocm}"
  [[ $jobs =~ ^[1-9][0-9]*$ ]] || {
    error "Invalid STRATA_BUILD_JOBS: ${jobs}"
    return 1
  }

  export PATH="/opt/rocm/bin:/opt/rocm/llvm/bin:${PATH}"
  export HIP_PATH=/opt/rocm

  cmake -S "Strata-${pkgver}/engine" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_HIP_ARCHITECTURES="$archs" \
    -DCMAKE_HIP_COMPILER=/opt/rocm/llvm/bin/clang++ \
    -DCMAKE_HIP_COMPILER_ROCM_ROOT=/opt/rocm \
    -DCMAKE_HIP_FLAGS="-ffile-prefix-map=${srcdir}=/usr/src/${pkgname}-${pkgver}" \
    -DCMAKE_PREFIX_PATH="$cmake_prefix_path" \
    -DCMAKE_SKIP_RPATH=ON \
    -DSTRATA_BUILD_TESTS=OFF \
    -DSTRATA_ENABLE_CUDA=OFF \
    -DSTRATA_ENABLE_HIP=ON \
    -DSTRATA_PORTABLE=ON

  cmake --build build --target strata strata-device --parallel "$jobs"
}

package() {
  install -Dm755 build/strata "$pkgdir/usr/bin/strata"
  install -Dm755 build/strata-device "$pkgdir/usr/bin/strata-device"
  install -Dm644 "Strata-${pkgver}/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
