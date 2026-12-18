# Maintainer: SerShef <170794700+SerShef@users.noreply.github.com>

pkgname=qrookie-fix
pkgver=0.4.2
pkgrel=4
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
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/SerShef/QRookie/archive/refs/tags/v${pkgver}-fix4.tar.gz")
sha256sums=('141854b2f116f7234c0383716376879be88c58ce84493347009750b1d26a3a9c')

build() {
  cmake -B build -S "QRookie-${pkgver}-fix4" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build --target qrookie
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
