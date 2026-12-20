# Maintainer: Sqrilizz <https://github.com/Sqrilizz>

pkgname=ffind-rs-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="High-performance, multi-threaded file finder for Linux with gitignore support and fuzzy matching (prebuilt binary)"
arch=(x86_64)
url="https://github.com/f-toolbox/ffind"
license=(MIT)
provides=(ffind)
conflicts=(ffind ffind-rs)
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/ffind-v$pkgver-x86_64-linux-musl.tar.gz")
sha256sums=("747d132a9302ffde10ae1efe321705273f0ae99b10aeef857249002337ccd94b")

package() {
  cd "$srcdir/ffind-v$pkgver-x86_64-linux-musl"
  install -Dm 755 ffind -t "$pkgdir/usr/bin"
  install -Dm 644 ffind.1 -t "$pkgdir/usr/share/man/man1"
}
