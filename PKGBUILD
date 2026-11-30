# Maintainer: Michael Czigler <info at mcpcpc dot com>

pkgname=xwm
pkgver=0.1.7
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
sha256sums=('9401370d06c88484e091619dcd0c4c9f91c61150bd77c1197d34aa8e2f58b2d9')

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
