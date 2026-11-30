# Maintainer: Michael Czigler <info at mcpcpc dot com>

pkgname=xwm
pkgver=0.1.8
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
sha256sums=('04819c823ce8f072f7d4c907b02a2d2e505c6fbbe91091e881a57a15e949e8a7')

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
