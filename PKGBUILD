# Maintainer: yaoyaozijing <https://github.com/yaoyaozijing>
pkgname=plasma6-applets-scrivener-targets
_reponame=Plasma-Scrivener
pkgver=0.1.0
pkgrel=1
pkgdesc='Plasma 6 widget showing the targets and writing history of a Scrivener project'
arch=('x86_64' 'aarch64')
url="https://github.com/yaoyaozijing/${_reponame}"
license=('MIT')
depends=('kcmutils' 'ki18n' 'kirigami' 'libplasma' 'qt6-base' 'qt6-declarative')
makedepends=('cmake' 'extra-cmake-modules' 'kpackage')
optdepends=('krunner-scrivener: use its settings to list favorite and recent projects')
source=("${_reponame}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('295f076bd9043bf0bb84f0aaa902a63ee120b06abb700f831a174791824536c6')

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
