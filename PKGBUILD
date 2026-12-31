# Maintainer: gborzi <gborzi@gmail.com>
pkgname=xfig-qt
pkgver=1.0.0_rc1
pkgrel=1
pkgdesc="A QT6 interactive drawing tool"
arch=(x86_64)
url="https://github.com/FabianHassler/xfig-qt"
license=('LicenseRef-Xfig')
depends=(qt6-svg qt6-webengine hicolor-icon-theme fig2dev)
makedepends=(cmake)
provides=(xfig)
conflicts=(xfig)
source=(${pkgname}-${pkgver}.tar.gz::"${url}/archive/refs/tags/v${pkgver//_/-}.tar.gz")
sha256sums=('8dc76608e3f86bd9ebf707995938ae87dcb1938737d47ede8b111d428a5ad726')

prepare() {
   cd ${srcdir}/${pkgname}-${pkgver//_/-}
   sed -e 's/S_IWRITE/S_IWUSR/' -i core/e_delete.c
}

build() {
  cmake -S ${srcdir}/${pkgname}-${pkgver//_/-} \
    -B build -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_BUILD_TYPE=Release

  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --build build --target install
  install -Dm644 ${pkgname}-${pkgver//_/-}/LICENSE ${pkgdir}/usr/share/licenses/$pkgname/LICENSE
}
