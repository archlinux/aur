pkgname=gitmun-shell-core
pkgver=0.4.0
pkgrel=1
pkgdesc='Shared menu library and launcher for Gitmun file manager extensions'
arch=(x86_64)
url='https://github.com/cst8t/gitmun-shell'
license=(GPL-3.0-only)
depends=(glibc libgcc hicolor-icon-theme libnotify)
optdepends=('gitmun: desktop application, also available as an AppImage')
makedepends=(cargo cmake)
checkdepends=(git)
source=("gitmun-shell-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a8beec94d24c8089eb8eb9795db87040d67d2f88316287137fef94d7f7500297')

prepare() {
  cd "gitmun-shell-$pkgver"
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cmake -S "gitmun-shell-$pkgver/linux" -B build \
    -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
    -DCMAKE_BUILD_TYPE=None -DBUILD_KDE=OFF -DBUILD_GNOME=OFF
  CARGO_NET_OFFLINE=true cmake --build build
}

check() {
  cd "gitmun-shell-$pkgver"
  cargo test --frozen --target-dir ../build/cargo -p gitmun-shell-core -p gitmun-shell-launcher
}

package() {
  DESTDIR="$pkgdir" cmake --install build --component core
}
