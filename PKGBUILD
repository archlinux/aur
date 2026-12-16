# Maintainer: Sqrilizz <https://github.com/Sqrilizz>

pkgname=ffind-rs-bin
pkgver=0.5.0
pkgrel=2
pkgdesc="High-performance, multi-threaded file finder for Linux with gitignore support and fuzzy matching (prebuilt binary)"
arch=(x86_64)
url="https://github.com/f-toolbox/ffind"
license=(MIT)
provides=(ffind)
conflicts=(ffind ffind-rs)
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/ffind-v$pkgver-x86_64-linux-musl.tar.gz")
sha256sums=("8c93266597e752c78ad3ce04a8f7702987f63526067d5cfe0c7bd80ba7acde13")

package() {
  cd "$srcdir/ffind-v$pkgver-x86_64-linux-musl"
  install -Dm 755 ffind -t "$pkgdir/usr/bin"
}
