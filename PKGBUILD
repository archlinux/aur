# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ecbuild
pkgver=3.16.0
pkgrel=1
pkgdesc="CMake-based build system used by ECMWF software"
arch=('any')
url="https://github.com/ecmwf/ecbuild"
license=('Apache-2.0')
depends=('bash' 'cmake')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('69442e80ea6b221c56083ad51cc88596524cef9d59df5ff47148517eeeb1d55f')

build() {
  cmake -B build -S "${pkgname}-${pkgver}" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 "${pkgname}-${pkgver}"/README.rst -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "${pkgname}-${pkgver}"/NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
