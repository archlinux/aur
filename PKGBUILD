# Maintainer: Eternal_night <learnzwk@gmail.com>

pkgname=any-listen-desktop-bin
pkgver=0.11.0
pkgrel=1
pkgdesc='A cross-platform private music playback service'
_upstreamver="${pkgver//_/-}"
arch=('x86_64' 'aarch64')
url='https://github.com/any-listen/any-listen-desktop'
license=('custom:AGPL-3.0-based')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'gtk3'
    'libcups'
    'libnotify'
    'libsecret'
    'libxss'
    'libxtst'
    'mesa'
    'nss'
    'util-linux-libs'
    'xdg-utils'
)
optdepends=('libappindicator: StatusNotifierItem tray icon support')
provides=("any-listen-desktop=$pkgver")
conflicts=('any-listen-desktop')
options=('!strip' '!debug')

source_x86_64=("${url}/releases/download/v${_upstreamver}/any-listen_${_upstreamver}_amd64.deb")
source_aarch64=("${url}/releases/download/v${_upstreamver}/any-listen_${_upstreamver}_arm64.deb")
sha256sums_x86_64=('078d87fa51aae4f6533f4a3dcc2c988eb7497eb3c23c99ad5a96658e8cfef24f')
sha256sums_aarch64=('e52d5aa39e204eaad36c3c4c865d3fbf9293f48e1158775178f995d8ae9acb4b')

package() {
    local _debarch _deb
    case "$CARCH" in
        x86_64) _debarch=amd64 ;;
        aarch64) _debarch=arm64 ;;
    esac
    _deb="any-listen_${_upstreamver}_${_debarch}.deb"

    bsdtar -xf "${srcdir}/${_deb}" -C "${srcdir}" 'data.tar.*'
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s /opt/any-listen/any-listen "${pkgdir}/usr/bin/any-listen"

    local _desktop="${pkgdir}/usr/share/applications/any-listen.desktop"
    sed -i 's|^Exec=/opt/any-listen/any-listen|Exec=/usr/bin/any-listen|' "${_desktop}"

    install -Dm644 \
        "${pkgdir}/opt/any-listen/resources/licenses/license_en.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
