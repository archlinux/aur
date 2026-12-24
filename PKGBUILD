# Maintainer: quietvoid <tcChlisop0@gmail.com>

pkgname=subrandr
pkgver=1.5.0
pkgrel=1
pkgdesc='A subtitle rendering library'
_rootdir="${pkgname}-${pkgver}"
arch=('x86_64')
url='https://github.com/afishhh/subrandr'
license=('MPL-2.0')
depends=('glibc' 'libgcc' 'fontconfig' 'freetype2' 'harfbuzz')
makedepends=('cargo')
conflicts=('subrandr')
provides=('subrandr' 'libsubrandr.so')
source=("${_rootdir}.tar.gz::https://github.com/afishhh/subrandr/archive/v${pkgver}.tar.gz")
b2sums=('461fc1361dbbb60a35c7553b54efaa9cc7abcd66aa6a646ed6f21d71421ce53b0e96ce5254339ccca72856f4f4f7f17c2ab5238fe11da7738d5363a523cfa15d')

build() {
  cd "${_rootdir}"

  cargo xtask build
}

package() {
  cd "${_rootdir}"

  # destdir currently expects the prefix to be included
  cargo xtask install \
    --destdir "${pkgdir}/usr" \
    --prefix "${pkgdir}/usr"


  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
