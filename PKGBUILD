# Maintainer: Mahan Nasseri <mahisokhary@gmail.com>
# Maintainer: Amirhesam Bandegan <amirhesambnd1387@gmail.com>

pkgname=atoll
pkgver=0.2.0
pkgrel=1
pkgdesc="Native cross-platform Dynamic Island & Desktop HUD built with C++20 and Qt 6/QML"
arch=('x86_64')
url="https://github.com/ahbandegan/Atoll"
license=('GPL-3.0-or-later')
depends=(
    'qt6-base'
    'qt6-declarative'
    'qt6-svg'
    'libx11'
    'libxfixes'
    'openssl'
)
makedepends=(
    'cmake'
    'ninja'
    'gcc'
    'pkgconf'
    'layer-shell-qt'
)
optdepends=(
    'layer-shell-qt: native Wayland overlay anchoring via zwlr_layer_shell_v1'
    'libpulse: PipeWire/PulseAudio fallback for non-MPRIS media players (mpv, ffplay)'
    'upower: wireless peripheral battery monitoring'
    'bluez: Bluetooth device battery reporting'
)
source=(
	"${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=(
	'f22a2040b44f73d424fce5d55d8d050331c78ca44ffec32822334e733d285489'
)

build() {
    cmake \
	-B "${srcdir}/build" \
	-S "${srcdir}/Atoll-${pkgver}" \
	-G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build "${srcdir}/build"
}

package() {
    DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"
}

