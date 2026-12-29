# Maintainer: Mahan Nasseri <mahisokhary@gmail.com>
# Maintainer: Amirhesam Bandegan <amirhesambnd1387@gmail.com>

pkgname=atoll
pkgver=1.0.0
pkgrel=1
pkgdesc="Native cross-platform Dynamic Island & Desktop HUD built with C++20 and Qt 6/QML"
arch=('x86_64')
url="https://github.com/ahbandegan/Atoll"
license=('GPL-3.0-or-later')
depends=(
    'glibc'
    'hicolor-icon-theme'
    'layer-shell-qt'
    'libgcc'
    'libstdc++'
    'libx11'
    'libxfixes'
    'openssl'
    'qt6-base'
    'qt6-declarative'
    'qt6-multimedia'
)
makedepends=(
    'cmake'
    'ninja'
    'pkgconf'
)
optdepends=(
    'qt6-wayland: native Wayland session rendering'
    'mpd: native Music Player Daemon live queue and playback control'
    'libpulse: PipeWire/PulseAudio fallback for non-MPRIS media players (mpv, ffplay)'
    'upower: wireless peripheral battery monitoring'
    'bluez: Bluetooth device battery reporting'
)
backup=('etc/xdg/autostart/atoll.desktop')
source=(
	"${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=(
	'cf49a75d421da0fa9d280d9c6322f4effa997bacf436d8b01e755e4aaa2ce836'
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

