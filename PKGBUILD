pkgname=qbittorrent-remote-git
pkgver=0.9.0.r3.gf90a4b8
pkgrel=1
pkgdesc='Native Qt desktop client for remote qBittorrent servers (Git branch build)'
arch=('x86_64')
url='https://github.com/username227/qBittorrent-remote'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base' 'qt6-svg' 'qtkeychain-qt6' 'qt6-multimedia' 'ca-certificates' 'xdg-utils')
makedepends=('git' 'cmake' 'ninja')
provides=('qbittorrent-remote')
conflicts=('qbittorrent-remote')
source=("qBittorrent-remote::git+http://git@github.com/username227/qBittorrent-remote")
sha256sums=('SKIP')
options=(!debug)
conflicts=('qbittorrent-remote')

pkgver() {
    cd "$srcdir/qBittorrent-remote"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cmake -S "$srcdir/qBittorrent-remote" -B "$srcdir/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DQBT_REMOTE_REQUIRE_KEYCHAIN=ON \
    -DBUILD_TESTING=OFF
  cmake --build "$srcdir/build"
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}
