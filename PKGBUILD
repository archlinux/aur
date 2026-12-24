# Maintainer: Keshav Bhatt <keshavnrj@gmail.com>

pkgname=colorsmith
pkgver=1.2.0
pkgrel=1
pkgdesc="Color picker, palette maker, CSS gradient generator and contrast checker"
arch=('x86_64')
url="https://ktechpit.com/USS/public/product.php?slug=colorsmith"
license=('GPL-3.0-or-later' 'MIT')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libstdc++'
  'libxcb'
  'qt6-base'
  'qt6-svg'
)
makedepends=(
  'cmake'
  'ninja'
)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/keshavbhatt/ColorSmith/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('30d2187c63946123d86eb2c9159f3d9d2384335f5b9c8bd73d164705c5234484')

build() {
  cmake -B build -S "ColorSmith-${pkgver}" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=OFF \
    -Wno-dev
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  cd "ColorSmith-${pkgver}"
  install -Dm644 libs/KtechpitApps/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.KtechpitApps"
  install -Dm644 libs/ktechpit-style/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.ktechpit-style"
}
