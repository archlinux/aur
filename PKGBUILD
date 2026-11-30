# KWin Snow effect — packaged from the tagged GitHub release (vX.Y.Z).
#
# KWin has no stable out-of-tree ABI for native effects: this package is
# built against the host kwin headers and must be rebuilt whenever Arch
# updates KWin (bump pkgrel or let an AUR submission track upstream tags).
#
# The upstream CMake project() still hard-codes VERSION 0.2.0, so the
# release tag is injected via -DSNOW_PACKAGE_VERSION below.
#
# KWin ABI compatibility (6.6/6.7/6.8 API generations) is handled upstream
# via CMake compile definitions (SNOW_KWIN_*), so no local patching is
# needed.

pkgname=kwin-effect-snow
pkgver=0.4.0
pkgrel=1
pkgdesc='Native KWin effect that renders falling snow on windows and panels'
arch=('x86_64')
url='https://github.com/joepadmiraal/kwin-snow'
license=('GPL-2.0-or-later')
depends=('kwin' 'qt6-base' 'kconfig' 'kcoreaddons' 'ki18n' 'kcmutils' 'libepoxy')
makedepends=(
    'kwin'
    'cmake'
    'ninja'
    'extra-cmake-modules'
    'qt6-base'
    'qt6-declarative'
    'kconfig'
    'kconfigwidgets'
    'kcoreaddons'
    'ki18n'
    'kcmutils'
    'kwindowsystem'
    'vulkan-headers'
)
source=(
    "https://github.com/joepadmiraal/kwin-snow/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=('e279bc328e6b2ff92718291ab8ff1a159f37f1a29e86de91c42496d0954c164d')

build() {
    cmake -B "${srcdir}/build" \
        -S "${srcdir}/kwin-snow-${pkgver}" \
        -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DSNOW_PACKAGE_VERSION="${pkgver}" \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DSNOW_QT_PLUGIN_DIR=/usr/lib/qt6/plugins \
        -DBUILD_TESTING=OFF
    cmake --build "${srcdir}/build"
}

package() {
    DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"
}
