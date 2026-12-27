# Maintainer: Marcel Hasler <mahasler at gmail dot com>
pkgname=plasma6-applets-mpdnowplaying
_pkgname=mpdnowplaying
pkgver=0.6.1
pkgrel=1
pkgdesc="MPD plasmoid for Plasma 6."
arch=('x86_64')
url="https://github.com/marcelh83/mpdnowplaying"
license=('GPL-3.0-or-later')
depends=('glibc' 'libstdc++' 'qt6-base' 'qt6-declarative' 'kirigami' 'plasma5support' 'libplasma' 'libmpdclient')
makedepends=('extra-cmake-modules')
conflicts=("plasma5-applets-mpdnowplaying" "${pkgname}")
provides=("${pkgname}")
source=("mpdnowplaying-0.6.1.tar.gz::https://github.com/marcelh83/mpdnowplaying/archive/refs/tags/v0.6.1.tar.gz")
sha256sums=('df635838c282a66bd13166a04fd60622c5ba4264e0246affbd7f9de7161d842c')

prepare() {
  mkdir -p build
}

build() {
  cd build
  cmake ../${_pkgname}-${pkgver} \
    -DCMAKE_INSTALL_PREFIX=$(/usr/lib/qt6/bin/qtpaths6 --install-prefix)
  make
}

package() {
  cd build
  make install DESTDIR="${pkgdir}"
}
