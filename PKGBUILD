# Maintainer: Kozika <kozikakkozika+aur at gmail dot com>

pkgname=gimex
pkgver=0.3.3
pkgrel=1
pkgdesc='Fcitx5 frontend for Google Japanese Input running under Wine'
arch=('x86_64')
url='https://github.com/owasikohu/gimex'
license=('BSD-3-Clause')
depends=(
  'awk'
  'ca-certificates'
  'coreutils'
  'curl'
  'fcitx5'
  'glibc'
  'libgcc'
  'libstdc++'
  'sh'
  'wine>=11'
)
makedepends=('cmake' 'mingw-w64-gcc')
checkdepends=('util-linux')
optdepends=(
  'fcitx5-configtool: configure Fcitx5 input methods'
  'noto-fonts-cjk: Japanese font support'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('17b982f44bfdd0c9c5b48cdf051d854ed7514812ff0dfa872bbe3c30277f49e5')

prepare() {
  cd "${pkgname}-${pkgver}"
  # Keep the CLI's helper lookup in sync with the Arch install location.
  sed -i 's|libexec/gimex|lib/gimex|g' CMakeLists.txt cli.cpp
}

build() {
  cmake -S "${pkgname}-${pkgver}" -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  mv "${pkgdir}/usr/share/doc/${pkgname}/copyright" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
