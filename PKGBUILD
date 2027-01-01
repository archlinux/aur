# Maintainer: Flamey <flamey@hexa.blue>
pkgname=onioninator-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Simple VPN client based on the Tor network with a KDE Plasma 6 Kirigami UI (prebuilt binary)'
arch=('x86_64')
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
optdepends=(
    'iproute2: system-wide Tor routing table setup'
    'libplasma: KDE Plasma 6 system tray applet'
    'lyrebird: obfs4 and WebTunnel pluggable transport bridges'
    'nftables: system-wide Tor routing and kill switch'
    'plasma5support: KDE Plasma 6 system tray applet daemon commands'
    'polkit: system-wide Tor routing elevation'
)
provides=('onioninator')
conflicts=('onioninator')
options=('!strip' '!debug')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/onioninator-${pkgver}-x86_64.tar.gz")
# Run `updpkgsums` after uploading the release tarball to GitHub Releases.
sha256sums_x86_64=('1b8862a7212f2aedfb86bb863e14cbb5e24824a601b73f9909c66982ad8ef09e')

package() {
    cd "onioninator-${pkgver}-x86_64"

    local bin
    for bin in onioninatord onioninator-ctl onioninator-run onioninator-net-helper onioninator-gui; do
        install -Dm755 "bin/${bin}" "${pkgdir}/usr/bin/${bin}"
    done

    install -Dm644 share/applications/blue.hexa.onioninator.desktop \
        "${pkgdir}/usr/share/applications/blue.hexa.onioninator.desktop"
    install -Dm644 share/icons/hicolor/scalable/apps/onioninator.svg \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/onioninator.svg"
    install -Dm644 lib/systemd/user/onioninatord.service \
        "${pkgdir}/usr/lib/systemd/user/onioninatord.service"
    install -Dm644 share/polkit-1/actions/blue.hexa.onioninator.nethelper.policy \
        "${pkgdir}/usr/share/polkit-1/actions/blue.hexa.onioninator.nethelper.policy"

    find share/plasma/plasmoids/blue.hexa.onioninator.applet -type f -exec sh -c '
        pkgdir="$1"
        shift
        for f; do
            install -Dm644 "$f" "${pkgdir}/usr/${f}"
        done
    ' sh "${pkgdir}" {} +

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
