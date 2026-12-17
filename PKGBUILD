# Maintainer: Sam M

pkgname=xur
pkgver=0.1.16
pkgrel=1
pkgdesc='The Xur programming language, plus xur-stub for injecting .xur scripts into processes (prebuilt release)'
arch=('x86_64')
url='https://xur.sh/'
license=('MIT OR Apache-2.0')
options=('!strip' '!debug')
_repo="https://github.com/pigeonhands/$pkgname"
source=("$pkgname-$pkgver-bundle.tar.gz::$_repo/releases/download/v$pkgver/$pkgname-$pkgver-bundle.tar.gz")
sha256sums=('78552577da1dddb1cac95873d7ea8656a45139185bf609df62fe9854e04e32b5')

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 bin/xur -t "$pkgdir/usr/bin/"

  # `xur stub` looks for the stub in /usr/lib/xur/ (among other places).
  install -Dm755 lib/libxur_stub.so -t "$pkgdir/usr/lib/$pkgname/"
  install -Dm644 lib/xur_stub.dll -t "$pkgdir/usr/lib/$pkgname/"

  install -Dm644 share/man/man1/*.1 -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 share/man/man7/*.7 -t "$pkgdir/usr/share/man/man7/"
}
