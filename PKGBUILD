# Maintainer: SerShef <170794700+SerShef@users.noreply.github.com>

pkgname=qrookie-fix
pkgver=0.4.2
pkgrel=3
pkgdesc='Download and install Quest games from ROOKIE Public Mirror'
arch=('x86_64')
url='https://github.com/SerShef/QRookie'
license=('GPL-3.0-or-later')
depends=(
  hicolor-icon-theme
  qt6-base
  qt6-declarative
  qcoro
  kirigami
  qqc2-breeze-style
  xdg-utils
  7zip
  android-tools
  android-sdk-build-tools
  android-apktool
)
makedepends=(cmake extra-cmake-modules)
provides=('QRookie' 'qrookie-vrp')
conflicts=('qrookie-vrp')
replaces=('qrookie-vrp')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/SerShef/QRookie/archive/refs/tags/v${pkgver}-fix3.tar.gz")
sha256sums=('c0fa0e7b3e6388e087bca1e29826e3bb69aa570bb8c8999f0a443b5a1dff69d3')

build() {
  cmake -B build -S "QRookie-${pkgver}-fix3" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build --target qrookie
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
