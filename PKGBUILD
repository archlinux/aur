pkgname=qbittorrent-remote
pkgver=0.9.0
pkgrel=1
pkgdesc='Native Qt desktop client for remote qBittorrent servers'
arch=('x86_64')
url='https://github.com/username227/qBittorrent-remote'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base' 'qt6-svg' 'qtkeychain-qt6' 'qt6-multimedia' 'ca-certificates' 'xdg-utils')
makedepends=('cmake' 'ninja')
source=("${url}/releases/download/v${pkgver}/qbittorrent-remote_${pkgver}.orig.tar.xz")
sha256sums=('c0630caeb4e385c2138d55026670b41f404e238c80e5819f8148f3d92b57855d')
options=(!debug)
conflicts=('qbittorrent-remote-git')

build() {
  cmake -S "$srcdir/qbittorrent-remote-$pkgver" -B "$srcdir/build" -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DQBT_REMOTE_RELEASE_BUILD=ON \
    -DQBT_REMOTE_REQUIRE_KEYCHAIN=ON \
    -DBUILD_TESTING=OFF
  cmake --build "$srcdir/build"
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}
