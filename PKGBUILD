# Maintainer: Reki <reki@nekolayer.net>
pkgname=transmission-lt
pkgver=0.2.4
pkgrel=1
pkgdesc="Transmission-compatible torrent server on libtorrent-rasterbar"
arch=('x86_64' 'aarch64')
url="https://github.com/rioky/transmission-lt"
license=('GPL-2.0-or-later')
depends=('glibc' 'gcc-libs' 'openssl')
makedepends=('cmake' 'gcc' 'git')
options=('!debug')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
  cmake -S "$pkgname" -B build -DCMAKE_BUILD_TYPE=Release
  cmake --build build --parallel
}

package() {
  # Only the daemon binary: cmake --install would also lay down the
  # FetchContent libtorrent headers/static libs, which the package
  # does not need (libtorrent is linked statically).
  install -Dm755 "build/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$pkgname/packaging/arch/transmission-lt.service" \
    "$pkgdir/usr/lib/systemd/user/transmission-lt.service"
  install -Dm644 "$pkgname/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
