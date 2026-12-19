# Maintainer: Sqrilizz <https://github.com/Sqrilizz>

pkgname=ffind-rs-bin
pkgver=0.5.4
pkgrel=1
pkgdesc="High-performance, multi-threaded file finder for Linux with gitignore support and fuzzy matching (prebuilt binary)"
arch=(x86_64)
url="https://github.com/f-toolbox/ffind"
license=(MIT)
provides=(ffind)
conflicts=(ffind ffind-rs)
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/ffind-v$pkgver-x86_64-linux-musl.tar.gz")
sha256sums=("0e38c52b6905798ff529567b591cdf48384193a94112c2490d0598c080ba1bb6")

package() {
  cd "$srcdir/ffind-v$pkgver-x86_64-linux-musl"
  install -Dm 755 ffind -t "$pkgdir/usr/bin"
  install -Dm 644 ffind.1 -t "$pkgdir/usr/share/man/man1"
}
