# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-lxqt-tray
pkgver=1.0.0
pkgrel=1
pkgdesc="LXQt Panel Plugin for NBFC-Linux"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/nbfc-lxqt-tray"
license=('GPL-3.0-or-later')
makedepends=('cmake' 'lxqt-panel' 'qt6-base')
# fix: namcap E: Dependency libgcc/libstdc++/glibc detected and not included --
# declare the ELF runtime provider packages (current Arch names owning the
# DT_NEEDED sonames libgcc_s.so.1 / libstdc++.so.6 / libc.so.6).
depends=('lxqt-panel' 'qt6-base' 'libstdc++' 'libgcc' 'glibc')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/nbfc-lxqt-tray/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('8873392acdfc65141f342e8fbd7ece20ba242dc5a9c65e4b03fe62bfbf90eb00')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  cmake -B build -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

  DESTDIR="$pkgdir" cmake --install build
}

# vim:set ts=2 sw=2 et:
