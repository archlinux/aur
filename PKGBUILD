# Maintainer: Zoron <zoronlivingston at gmail.com>

pkgname=wgshadertoy
pkgver=0.4.0
pkgrel=1
pkgdesc="A WGSL playground inspired by Shadertoy"
arch=('any')
url="https://github.com/fralonra/wgshadertoy"
license=('MIT')
makedepends=('rust')
source=("https://github.com/fralonra/$pkgname/archive/v${pkgver}.tar.gz")
sha256sums=('bb98f425fc15b8d8019869c5c3685c848ca7a29ed0d7fa8aa2cdd489eb0ea9b2')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  GIT_COMMIT_HASH="1b7eae9" cargo build --release
}

package() {
  cd "$srcdir/$pkgname-$pkgver"

  install -Dm755 target/release/$pkgname         "$pkgdir/usr/bin/$pkgname"
  install -Dm644 extra/linux/WgShadertoy.desktop "$pkgdir/usr/share/applications/io.github.fralonra.WgShadertoy.desktop"
  install -Dm644 extra/logo/$pkgname.svg         "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.fralonra.WgShadertoy.svg"
}
