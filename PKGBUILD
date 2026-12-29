# Maintainer: Sam M

pkgname=xur
pkgver=0.3.0
pkgrel=1
pkgdesc='The Xur programming language, plus xur-stub for injecting .xur scripts into processes (prebuilt release)'
arch=('x86_64')
url='https://xur.sh/'
license=('MIT OR Apache-2.0')
options=('!strip' '!debug')
_repo="https://github.com/pigeonhands/$pkgname"
source=("$pkgname-$pkgver-bundle.tar.gz::$_repo/releases/download/v$pkgver/$pkgname-$pkgver-bundle.tar.gz")
sha256sums=('1854d4818696da4392bb112e034528585e6fe722f1d1aa7fdb18354e4a643cd7')

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 bin/xur -t "$pkgdir/usr/bin/"

  # `xur stub` looks for the stub in /usr/lib/xur/ (among other places).
  install -Dm755 lib/libxur_stub.so -t "$pkgdir/usr/lib/$pkgname/"
  install -Dm644 lib/xur_stub.dll -t "$pkgdir/usr/lib/$pkgname/"

  install -Dm644 share/man/man1/*.1 -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 share/man/man7/*.7 -t "$pkgdir/usr/share/man/man7/"

  install -d "$pkgdir/usr/share/$pkgname"
  cp -r --no-preserve=mode,ownership share/xur/example "$pkgdir/usr/share/$pkgname/"
}
