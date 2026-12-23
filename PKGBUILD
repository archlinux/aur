# Maintainer: Ismaïl Bahloul <ismail@ismailbahloul.com>

# TuxMix — Open-source TotalMix replacement for RME audio interfaces on Linux
#
# Building from source requires Rust (cargo) and ALSA development headers.
#
# When a new version is tagged on GitHub, update pkgver and the source
# tarball checksum below.

pkgname=tuxmix
pkgver=0.4.1
pkgrel=1
pkgdesc="Open-source TotalMix replacement for RME audio interfaces on Linux"
arch=('x86_64')
url="https://github.com/ismail-bahloul/TuxMix"
# tuxmix-gui and tuxmix-tui are GPL-3.0-only (they link tuxmix-usb and
# tuxmix-sys); see the repo's COPYING and LICENSE.
license=('GPL-3.0-only')
depends=(
    'alsa-lib'
    'libgl'
    'systemd-libs'
)
makedepends=(
    'cargo'
)
# tuxmix-usb vendors and compiles libusb from C source (rusb's
# "vendored" feature — no runtime libusb dependency needed as a
# result). makepkg's default LTO CFLAGS break that vendored build
# (mixes LTO bitcode objects into a non-LTO Rust link, ending in
# "undefined symbol: libusb_*" — reproduced and confirmed locally):
# disable LTO for this package specifically.
options=('!lto')
# GitHub names the archive after the repo's real casing (TuxMix-*),
# not the lowercase pkgname — build()/package() cd into that below.
source=("${url}/archive/v${pkgver}/TuxMix-${pkgver}.tar.gz")
sha256sums=('2d85c6a301a737dcaa6c86035c3b088e748e3fd4cef44a96dbf3f5c84c0ade22')

build() {
    cd "${srcdir}/TuxMix-${pkgver}"
    cargo build --release --workspace
}

package() {
    cd "${srcdir}/TuxMix-${pkgver}"

    install -Dm755 "target/release/tuxmix-gui" \
        "${pkgdir}/usr/bin/tuxmix"
    install -Dm755 "target/release/tuxmix-tui" \
        "${pkgdir}/usr/bin/tuxmix-tui"

    install -Dm644 "tuxmix-gui/assets/tuxmix.desktop" \
        "${pkgdir}/usr/share/applications/tuxmix.desktop"
    install -Dm644 "tuxmix-gui/assets/tuxmix.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/tuxmix.svg"
    # The 0.4.0 source archive predates the symbolic tray icon.
    if [[ -f tuxmix-gui/assets/tuxmix-tray-symbolic.svg ]]; then
        install -Dm644 tuxmix-gui/assets/tuxmix-tray-symbolic.svg \
            "${pkgdir}/usr/share/icons/hicolor/scalable/status/tuxmix-tray-symbolic.svg"
    fi
    install -Dm644 "tuxmix-gui/assets/tuxmix-128.png" \
        "${pkgdir}/usr/share/icons/hicolor/128x128/apps/tuxmix.png"
    install -Dm644 "tuxmix-gui/assets/tuxmix-256.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/tuxmix.png"

    # Lets the logged-in user open the card for the USB backend.
    install -Dm644 "tools/udev/70-tuxmix.rules" \
        "${pkgdir}/usr/lib/udev/rules.d/70-tuxmix.rules"

    install -Dm644 "README.md" \
        "${pkgdir}/usr/share/doc/tuxmix/README.md"
    install -Dm644 "COPYING" \
        "${pkgdir}/usr/share/licenses/tuxmix/COPYING"
    # tuxmix-core, linked in, is MIT.
    install -Dm644 "LICENSE" \
        "${pkgdir}/usr/share/licenses/tuxmix/LICENSE"
}
