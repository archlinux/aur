# Maintainer: Daniel Kuehn <daniel@kuehn.foo>
pkgname=wordgen-bin
pkgver=0.5.4
pkgrel=1
pkgdesc='A CLI random word generator.'
arch=('x86_64')
url='https://github.com/wordgen/cli'
license=('AGPL-3.0-or-later')
provides=('wordgen')
conflicts=('wordgen')
source=("$url/releases/download/v$pkgver/wordgen-v$pkgver-linux-amd64.tar.gz")
sha256sums=('3a6aee62c954431da6bfb70d3540a200e42fff5b3a33de1aadf05c548433296e')

package() {
  cd "$srcdir/wordgen-v$pkgver-linux-amd64"

  install -Dm755 ./wordgen -t "$pkgdir/usr/bin/"
  install -Dm644 ./LICENSE -t "$pkgdir/usr/share/licenses/wordgen/"
}
