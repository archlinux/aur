# Maintainer: BloodshedRomance
pkgname=plasma-taskbar-taskmanager-shortcut
pkgver=1.0.0
pkgrel=1
pkgdesc="Adds a Task Manager entry to the KDE Plasma 6 panel right-click menu"
arch=(x86_64)
url="https://github.com/BloodshedRomance/$pkgname"
license=(LGPL-2.0-or-later)
depends=(gcc-libs glibc kconfig kcoreaddons kio kservice libplasma plasma-workspace qt6-base)
makedepends=(cmake extra-cmake-modules qt6-declarative)
optdepends=('mission-center: preferred task manager'
            'plasma-systemmonitor: fallback task manager')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2a5e4655dfc0c20c90e1bae7af99b03b4817c6501739303a581ca6d175704ace')

build() {
  cmake -B build -S "$pkgname-$pkgver" -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
