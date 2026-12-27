# Maintainer: BloodshedRomance
pkgname=plasma-taskbar-taskmanager-shortcut
pkgver=1.0.2
pkgrel=1
pkgdesc="Windows-style Task Manager shortcut for the KDE Plasma 6 taskbar right-click menu"
arch=(x86_64)
url="https://github.com/BloodshedRomance/$pkgname"
license=(LGPL-2.0-or-later)
depends=(gcc-libs glibc kconfig kcoreaddons kio kservice libplasma plasma-workspace qt6-base)
makedepends=(cmake extra-cmake-modules qt6-declarative)
optdepends=('mission-center: preferred task manager'
            'plasma-systemmonitor: fallback task manager')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6147ffa8de0e663a326d9c8cc207cff6f6951ddbc1c8cdf13f362d8f942e7a99')

build() {
  cmake -B build -S "$pkgname-$pkgver" -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
