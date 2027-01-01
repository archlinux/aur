# Maintainer: Flamey <flamey@hexa.blue>
pkgname=onioninator
pkgver=0.1.0
pkgrel=1
pkgdesc='Simple VPN client based on the Tor network with a KDE Plasma 6 Kirigami UI'
arch=('x86_64' 'aarch64')
url='https://github.com/ActuallyFlamey/Onioninator'
license=('GPL-3.0-only')
depends=(
    'gcc-libs'
    'glibc'
    'hicolor-icon-theme'
    'kirigami'
    'kirigami-addons'
    'qqc2-desktop-style'
    'qt6-base'
    'qt6-declarative'
    'qt6-websockets'
    'sqlite'
    'xz'
)
makedepends=('cargo')
optdepends=(
    'iproute2: system-wide Tor routing table setup'
    'libplasma: KDE Plasma 6 system tray applet'
    'lyrebird: obfs4 and WebTunnel pluggable transport bridges'
    'nftables: system-wide Tor routing and kill switch'
    'plasma5support: KDE Plasma 6 system tray applet daemon commands'
    'polkit: system-wide Tor routing elevation'
)
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
# Run `updpkgsums` after tagging the matching GitHub release.
sha256sums=('c56dd47bfd9d3bbfb0a4f6e124baf041931b57bdd1a3448600108e654013d29f')

prepare() {
    cd "Onioninator-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "Onioninator-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export QMAKE=/usr/bin/qmake6
    export CFLAGS="${CFLAGS:-} -ffile-prefix-map=${srcdir}=/usr/src/debug/${pkgname}"
    export CXXFLAGS="${CXXFLAGS:-} -ffile-prefix-map=${srcdir}=/usr/src/debug/${pkgname}"
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=${srcdir}=/usr/src/debug/${pkgname}"
    cargo build --frozen --release --workspace
}

check() {
    cd "Onioninator-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export QMAKE=/usr/bin/qmake6
    export CFLAGS="${CFLAGS:-} -ffile-prefix-map=${srcdir}=/usr/src/debug/${pkgname}"
    export CXXFLAGS="${CXXFLAGS:-} -ffile-prefix-map=${srcdir}=/usr/src/debug/${pkgname}"
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=${srcdir}=/usr/src/debug/${pkgname}"
    cargo test --frozen --workspace
}

package() {
    cd "Onioninator-${pkgver}"

    local bin
    for bin in onioninatord onioninator-ctl onioninator-run onioninator-net-helper onioninator-gui; do
        install -Dm755 "target/release/${bin}" "${pkgdir}/usr/bin/${bin}"
    done

    install -Dm644 packaging/linux/blue.hexa.onioninator.desktop \
        "${pkgdir}/usr/share/applications/blue.hexa.onioninator.desktop"
    install -Dm644 packaging/icons/onioninator.svg \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/onioninator.svg"

    sed 's|%h/.local/bin/onioninatord|/usr/bin/onioninatord|g' \
        packaging/linux/onioninatord.service \
        | install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/user/onioninatord.service"

    sed 's|/usr/local/bin/onioninator-net-helper|/usr/bin/onioninator-net-helper|g' \
        packaging/linux/blue.hexa.onioninator.nethelper.policy \
        | install -Dm644 /dev/stdin "${pkgdir}/usr/share/polkit-1/actions/blue.hexa.onioninator.nethelper.policy"

    find plasma-applet/blue.hexa.onioninator.applet -type f -exec sh -c '
        pkgdir="$1"
        shift
        for f; do
            rel="${f#plasma-applet/blue.hexa.onioninator.applet/}"
            install -Dm644 "$f" "${pkgdir}/usr/share/plasma/plasmoids/blue.hexa.onioninator.applet/${rel}"
        done
    ' sh "${pkgdir}" {} +

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
