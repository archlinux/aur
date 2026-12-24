# Maintainer: yaoyaozijing <https://github.com/yaoyaozijing>
pkgname=krunner-scrivener
_reponame=Krunner-Scrivener
pkgver=0.2.0
pkgrel=1
pkgdesc='KRunner plugin and Plasma 6 widget to search and open Scrivener projects'
arch=('x86_64' 'aarch64')
url="https://github.com/yaoyaozijing/${_reponame}"
license=('MIT')
depends=('kcmutils' 'kcoreaddons' 'ki18n' 'kio' 'kirigami' 'krunner' 'libplasma'
         'qt6-base' 'qt6-declarative')
makedepends=('cmake' 'extra-cmake-modules')
optdepends=('baloo: list .scrivx projects outside favorites/recent via the file index'
            'wine: open projects with Scrivener for Windows')
source=("${_reponame}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('b91e18736123c454868acf6fb078e1e803a8480e1f6650ea0a8988353cbaaffc')

build() {
  cmake -B build -S "${_reponame}-${pkgver}" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 "${_reponame}-${pkgver}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
