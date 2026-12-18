# Maintainer: Glaumar git@geekgo.tech

pkgname=qrookie-vrp
pkgver=0.4.2 # renovate: datasource=github-tags depName=glaumar/QRookie
pkgrel=2
pkgdesc='Download and install Quest games from ROOKIE Public Mirror'
arch=('x86_64')
url='https://github.com/glaumar/QRookie'
license=(GPL-3.0-or-later)
depends=(hicolor-icon-theme
  qt6-base
  qt6-declarative
  libgcc
  libstdc++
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
provides=(QRookie)
source=("https://github.com/glaumar/QRookie/archive/refs/tags/v${pkgver}.tar.gz"
  qrookie-mirror-fix.patch)
sha256sums=('e837e63a357c5ba08378fc5459ef966cc0617036e90ef2cf8717424a017c53c5'
            '751885281d1354630762f7e1d14e848a2793476e66b1e8abffbc6b5641a9103d')

prepare() {
  cd "QRookie-${pkgver}"
  # vrpirates.wiki is gone: read mirror config from
  # ~/.config/qrookie/vrp-public.json, fall back to the current public mirror
  # and send its X-API-Key (from https://github.com/SerShef/QRookie)
  patch -Np1 -i ../qrookie-mirror-fix.patch
}

build() {
  cmake -B build -S "QRookie-${pkgver}" -DCMAKE_BUILD_TYPE='Release' -DCMAKE_INSTALL_PREFIX='/usr'
  cmake --build build --target QRookie
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
