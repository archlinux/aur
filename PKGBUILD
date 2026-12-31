# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Contributor: schuay <jakob.gruber@gmail.com>
# Contributor: TDY <tdy@gmx.com>
# Contributor: Massimiliano Torromeo <Massimiliano.Torromeo AT gmail DOT com>

pkgname=openssh-askpass
pkgver=2.1.0
pkgrel=7
pkgdesc='A plasma-like passphrase dialog for ssh'
arch=(x86_64)
url='http://hugo.pereira.free.fr/software/index.php?page=package&package_list=software_list_qt4&package=openssh-askpass&full=0'
license=('GPL-2.0-or-later')
depends=(
  openssh
  glibc            # libc.so.6
  libgcc           # libgcc_s.so.1
  libstdc++        # libstdc++.so.6
  libx11           # libX11-xcb.so.1
  libxcb           # libxcb.so.1, libxcb-shape.so.0
  qt5-base         # libQt5Core.so.5, libQt5Gui.so.5, libQt5Widgets.so.5, libQt5Xml.so.5
  qt5-svg          # libQt5Svg.so.5
  qt5-x11extras    # libQt5X11Extras.so.5
  xcb-util-keysyms # libxcb-keysyms.so.1
  zlib             # libz.so.1
)
makedepends=(cmake)
provides=(x11-ssh-askpass)
source=("http://hugo.pereira.free.fr/software/tgz/${pkgname}-${pkgver}.tar.gz")
install="${pkgname}.install"
sha256sums=('d7728ae61b49b2e390d9e2c1faba3441c0e9899a86be887e0686042ab302be4b')

prepare() {
  cd "${pkgname}-${pkgver}"

  sed -i 's/cmake_minimum_required(VERSION 2.8.12)/cmake_minimum_required(VERSION 4.0.0)/' CMakeLists.txt
}

build() {
  cd "${pkgname}-${pkgver}"

  cmake -S . -B build \
    -DCMAKE_BUILD_TYPE='None' \
    -DCMAKE_INSTALL_PREFIX='/usr' \
    -DUSE_QT5='ON' \
    -Wno-dev
  cmake --build build
}

package() {
  cd "${pkgname}-${pkgver}"

  DESTDIR="${pkgdir}" cmake --install build
}
