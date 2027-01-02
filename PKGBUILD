# Maintainer: Eternal_night <learnzwk@gmail.com>

pkgname=any-listen-desktop-bin
pkgver=0.11.0
pkgrel=1
pkgdesc='A cross-platform private music playback service'
_upstreamver="${pkgver//_/-}"
arch=('x86_64')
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
makedepends=('libarchive')
checkdepends=('desktop-file-utils')
optdepends=('libappindicator: StatusNotifierItem tray icon support')
provides=("any-listen-desktop=$pkgver")
conflicts=('any-listen-desktop')
options=('!strip' '!debug')

source_x86_64=("${url}/releases/download/v${_upstreamver}/any-listen_${_upstreamver}_amd64.deb")
sha256sums_x86_64=('078d87fa51aae4f6533f4a3dcc2c988eb7497eb3c23c99ad5a96658e8cfef24f')

prepare() {
    local _deb="any-listen_${_upstreamver}_amd64.deb"

    bsdtar -xf "${srcdir}/${_deb}" -C "${srcdir}" 'data.tar.*'
    rm -rf "${srcdir}/pkgroot"
    mkdir -p "${srcdir}/pkgroot"
    bsdtar -xf "${srcdir}"/data.tar.* -C "${srcdir}/pkgroot"

    local _desktop="${srcdir}/pkgroot/usr/share/applications/any-listen.desktop"
    sed -i 's|^Exec=/opt/any-listen/any-listen|Exec=/usr/bin/any-listen|' "${_desktop}"
}

check() {
    local _root="${srcdir}/pkgroot"
    local _desktop="${_root}/usr/share/applications/any-listen.desktop"
    local _output

    if ! _output=$(desktop-file-validate "${_desktop}" 2>&1); then
        printf '%s\n' "${_output}" >&2
        return 1
    fi
    test -x "${_root}/opt/any-listen/any-listen"
    test -f "${_root}/opt/any-listen/resources/licenses/license_en.txt"
    grep -q '^Exec=/usr/bin/any-listen' "${_desktop}"
}

package() {
    bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s /opt/any-listen/any-listen "${pkgdir}/usr/bin/any-listen"

    local _desktop="${pkgdir}/usr/share/applications/any-listen.desktop"
    sed -i 's|^Exec=/opt/any-listen/any-listen|Exec=/usr/bin/any-listen|' "${_desktop}"

    install -Dm644 \
        "${pkgdir}/opt/any-listen/resources/licenses/license_en.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
