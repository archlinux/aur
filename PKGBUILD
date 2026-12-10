# Maintainer: Israel Roldan <israel.alberto.rv@gmail.com>
#
# Builds the release tarball of the tag v${pkgver} and installs the
# window (the command line tool is the audiovek-cli package):
#   - /usr/bin/audiovek-gui (the GTK 4 + libadwaita window)
#   - /usr/share/applications/io.github.airvzxf.audiovek.desktop
#   - /usr/share/metainfo/io.github.airvzxf.audiovek.metainfo.xml
#   - /usr/share/icons/hicolor/{scalable,symbolic}/apps/...
#   - /usr/share/bash-completion/completions/audiovek-gui
#
# Test locally from this directory: `makepkg -si`.
# After changing this file: `makepkg --printsrcinfo > .SRCINFO`.

pkgname=audiovek-gui
pkgver=0.14.0
pkgrel=1
pkgdesc="Control Bose Bluetooth headphones and speakers (GTK 4 window)"
arch=('x86_64' 'aarch64')
url="https://github.com/airvzxf/audiovek"
license=('AGPL-3.0-or-later')
depends=(
    'bluez'
    'gcc-libs'
    'glib2'
    'glibc'
    'gtk4>=1:4.22'
    'libadwaita>=1:1.9'
)
makedepends=('cargo')
# Called bose-connect-gui up to 0.10.0.
provides=('bose-connect-gui')
conflicts=('bose-connect-gui')
replaces=('bose-connect-gui')
optdepends=(
    'libpulse: restart the audio stream after a party-mode change (pactl)'
    'wireplumber: 44.1 kHz for Bluetooth speakers in party mode'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c4f628cd7fe2a4de53b515db64f2d8d5911b1318e7618a3c5d635413cf48dbbd')

_srcdir="audiovek-${pkgver}"

prepare() {
    cd "${_srcdir}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${_srcdir}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release \
        -p audiovek-gui
}

check() {
    cd "${_srcdir}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release \
        -p audiovek -p audiovek-gui
}

package() {
    cd "${_srcdir}"
    local linux=packaging/linux

    install -Dm755 target/release/audiovek-gui -t "${pkgdir}/usr/bin/"

    install -Dm644 "${linux}/desktop/audiovek-gui.desktop" \
        "${pkgdir}/usr/share/applications/io.github.airvzxf.audiovek.desktop"
    install -Dm644 "${linux}/metainfo/io.github.airvzxf.audiovek.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/io.github.airvzxf.audiovek.metainfo.xml"
    install -Dm644 "${linux}/icons/hicolor/scalable/apps/audiovek-gui.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.airvzxf.audiovek.svg"
    install -Dm644 "${linux}/icons/hicolor/symbolic/apps/audiovek-gui.svg" \
        "${pkgdir}/usr/share/icons/hicolor/symbolic/apps/io.github.airvzxf.audiovek-symbolic.svg"
    install -Dm644 "${linux}/bash-completion/audiovek-gui" \
        "${pkgdir}/usr/share/bash-completion/completions/audiovek-gui"

    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
