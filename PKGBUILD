# Maintainer: nagar
# Maintainer: crux <crrvx@outlook.com>

pkgname=nectarlink-bin
pkgver=0.1.7
pkgrel=2
pkgdesc="Your Android phone and your PC, working as one"
url="https://nectarlink.org"
arch=('x86_64' 'aarch64')
# GPL-3.0-or-later with the upstream app-store exception; core libraries are MPL-2.0
license=('GPL-3.0-or-later' 'MPL-2.0')
depends=('gtk3' 'nss' 'alsa-lib' 'hicolor-icon-theme'
         'qt6-base' 'qt6-declarative'
         'libxcb' 'xcb-util' 'xcb-util-cursor' 'xcb-util-image'
         'xcb-util-keysyms' 'xcb-util-renderutil' 'xcb-util-wm'
         'libxkbcommon-x11')
optdepends=(
    'v4l2loopback-dkms: phone as webcam'
    'pipewire-pulse: phone as microphone and audio'
)
provides=("nectarlink=${pkgver}")
conflicts=('nectarlink' 'nectarlink-git')
options=('!strip' '!debug')
install=nectarlink-bin.install

source=(
    'nectarlink-desktop.sh'
    'nectarlink-bin.install'
)
source_x86_64=("nectarlink-v${pkgver}-x64.tar.gz::https://github.com/thtbee/nectarlink/releases/download/v${pkgver}/Nectarlink-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("nectarlink-v${pkgver}-aarch64.tar.gz::https://github.com/thtbee/nectarlink/releases/download/v${pkgver}/Nectarlink-${pkgver}-linux-aarch64.tar.gz")
sha256sums=('43b2e73a60494a0f0961627e2a9c29d580335af3db0a6052f595dea68a29c2f9'
            '7a29c11637416a51f148c110a3b2a0da900465d66935b59b727517f53f6a0d72')
sha256sums_x86_64=('1a965ced7421efe2783a6ee17b95fb293d8e375b558902b1f26fa9f3bf5f79fc')
sha256sums_aarch64=('d4b0b087fbfaa1addb2f798a0172483c39009ce0715fa2388bf37db2564886ae')

package() {
    local _srcdir="${srcdir}/Nectarlink-${pkgver}-linux-${CARCH}"
    local _appdir="${pkgdir}/opt/nectarlink"

    # 1. Main binaries and runtime resources (preserve upstream layout)
    install -dm0755 "${_appdir}"
    install -Dm0755 \
        "${_srcdir}/nectarlink-desktop" \
        "${_appdir}/nectarlink-desktop"
    install -Dm0755 \
        "${_srcdir}/nectarlink-agent" \
        "${_appdir}/nectarlink-agent"
    install -Dm0755 -t \
        "${_appdir}" \
        "${_srcdir}"/libnectarlink-video-ffmpeg*.so
    install -Dm0644 -t \
        "${_appdir}" \
        "${_srcdir}/LICENSE" \
        "${_srcdir}/THIRD-PARTY-NOTICES.txt" \
        "${_srcdir}/VERSION" \
        "${_srcdir}/qt.conf" \
        "${_srcdir}"/nectarlink_*.qm

    cp -a --no-preserve=ownership \
        "${_srcdir}/lib" \
        "${_srcdir}/plugins" \
        "${_srcdir}/qml" \
        "${_appdir}/"

    # 2. /usr/bin launcher
    install -Dm0755 \
        "${srcdir}/nectarlink-desktop.sh" \
        "${pkgdir}/usr/bin/nectarlink-desktop"

    # 3. Desktop file, icons, and metainfo
    install -Dm0644 \
        "${_srcdir}/share/applications/nectarlink.desktop" \
        "${pkgdir}/usr/share/applications/nectarlink.desktop"
    install -Dm0644 \
        "${_srcdir}/share/metainfo/org.nectarlink.desktop.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/org.nectarlink.desktop.metainfo.xml"

    install -dm0755 "${pkgdir}/usr/share/icons/hicolor"
    cp -a --no-preserve=ownership \
        "${_srcdir}/share/icons/hicolor/." \
        "${pkgdir}/usr/share/icons/hicolor/"

    # 4. Licenses
    install -Dm0644 \
        "${_srcdir}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm0644 \
        "${_srcdir}/THIRD-PARTY-NOTICES.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.txt"
}
