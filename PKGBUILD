# Maintainer: SerShef <170794700+SerShef@users.noreply.github.com>

pkgname=qrookie-fix
pkgver=0.4.2
pkgrel=8
pkgdesc='Download and install Quest games from ROOKIE (fixed) Public Mirror'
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
source=("QRookie-${pkgver}-fix6-source.tar.gz::https://github.com/SerShef/QRookie/releases/download/v${pkgver}-fix6/QRookie-${pkgver}-fix6-source.tar.gz")
sha256sums=('a470c6a200c45f3c2487dcc3c53d22f514056b8611596cccfdfa8d6a29a3f8fb')

build() {
  cmake -B build -S "QRookie-${pkgver}-fix6" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build --target qrookie
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
