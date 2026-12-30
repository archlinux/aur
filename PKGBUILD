pkgname=qt-calc
pkgver=1.1.0
pkgrel=1
pkgdesc="A clean, simple calculator with standard, scientific, programmer and graphing modes and unit converters"
arch=('x86_64' 'aarch64')
url="https://github.com/wheat32/qt-calc"
license=('GPL-3.0-only AND MIT')
depends=(
    'hicolor-icon-theme'
    'mpfr'
    'qt6-base'
    'qt6-svg'
)
makedepends=(
    'cmake'
    'ninja'
    'git'
    'qt6-tools'
)
source=(
  "git+https://github.com/wheat32/qt-calc.git#tag=v${pkgver}"
)
sha256sums=('7c0d4a61d5fd82bd28d2124198f8739f9fd0d67f9990e971ac6a07c0f0db2df4')

build() {
    cmake -S "${srcdir}/${pkgname}/src" \
          -B build \
          -G Ninja \
          -DCMAKE_BUILD_TYPE=Release \
          -DCMAKE_INSTALL_PREFIX=/usr \
          -DREQUIRE_TRANSLATIONS=ON \
          -DBUILD_TESTING=OFF

    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build

    # The icons inside of the program are Bootstrap Icons, which are MIT
    install -Dm644 "${srcdir}/${pkgname}/src/assets/LICENSE-bootstrap-icons" \
        -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
