# Maintainer: taotieren <admin@taotieren.com>
# Contributor: Michael Czigler <info at mcpcpc dot com>

pkgname=xwm
pkgver=0.1.9
pkgrel=1
pkgdesc="A tiny XCB floating window manager"
url="https://github.com/mcpcpc/xwm"
arch=($CARCH)
license=('MIT')
depends=(
  libxcb
  xcb-util-keysyms
)
makedepends=(
  git
)
source=("${pkgname}::git+$url.git#tag=$pkgver")
sha256sums=('48034a2fdbebe1988b7c92f78e75d0da108780f0e00b8b9590f011f615fe59cd')

prepare() {
  git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
  cd "${srcdir}/${pkgname}"
  make
}

package() {
  cd "${srcdir}/${pkgname}"
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -TDm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
