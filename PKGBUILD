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
    local supported=' gfx1010 gfx1011 gfx1012 gfx1030 gfx1031 gfx1032 gfx1034 gfx1100 gfx1101 gfx1102 gfx1152 gfx1153 gfx1170 gfx1171 gfx1172 gfx1200 gfx1201 gfx1250 '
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
}

package() {
  install -Dm755 build/strata "$pkgdir/usr/bin/strata"
  install -Dm755 build/strata-device "$pkgdir/usr/bin/strata-device"
  install -Dm644 "Strata-${pkgver}/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
