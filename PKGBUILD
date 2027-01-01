# Maintainer: João Dias <joaovodias at gmail dot com>
# SPDX-FileCopyrightText: 2026 João Dias <joaovodias at gmail dot com>
#
# SPDX-License-Identifier: 0BSD


pkgname="echo-music-player-bin"
_pkgname="echo-music-player"
pkgid="dev.brahmkshatriya.echo"
appname="Echo"
pkgdesc="Just a music player."
license=('GPL-3.0')
url="https://github.com/brahmkshatriya/echo"
pkgrel=5
pkgver=1.1.1
arch=('x86_64')
sha256sums=(
    'SKIP'
    'SKIP'
)
noextract=(
    "*.AppImage"
)
provides=("$_pkgname")
conflicts=("${_pkgname}-git")
options=(!strip)
source=(
    "${appname}-${pkgver}.zip::https://nightly.link/brahmkshatriya/echo/workflows/nightly/main/echo-linux-x64.zip"
    "echo-music-player"
)
makedepends=()
depends=(
    'sdl3'
)
optdepends=()


pkgver() {
    curl -fSsL "https://api.github.com/repos/brahmkshatriya/echo/tags" | \
        jq -r ".[0].name" | \
        sed -Ee 's/^[a-zA-Z-]+([0-9]+\.[0-9]+(\.[0-9]+)?)/\1/'
}

prepare() {
    # i'm not storing the echo assets in the package cuz i don't wanna enter in a legal trouble lol
    mv -f "$(find $PWD -regex ".*[.]AppImage" | xargs)" "${appname}.AppImage"
    "./${appname}.AppImage" --appimage-extract
}

package() {
    imageroot="$PWD/squashfs-root"

    # fix desktop entry's Exec prop
    cat "${imageroot}/${pkgid}.desktop" | \
        sed -Ee 's|^((Try)?Exec=).*$|\1/usr/bin/'$_pkgname'|g' \
            -e 's|^(Icon=.*)|\1.png|g' \
            -e 'S|^(StartupWMClass=)|\1echoapp|g' | \
        tee "${imageroot}/${pkgid}.desktop" > /dev/null

    # install AppImage
    install -Dm 755 "${appname}.AppImage" "${pkgdir}/opt/${pkgid}/${appname}.AppImage"
    # install wrapper
    install -Dm 755 "$_pkgname" "${pkgdir}/usr/bin/$_pkgname"
    # install desktop entry
    install -Dm 644 "${imageroot}/${pkgid}.desktop" "${pkgdir}/usr/share/applications/${pkgid}.desktop"
    # install icon (and links to alternative names)
    install -Dm 644 "${imageroot}/${pkgid}.png" "${pkgdir}/usr/share/icons/hicolor/512x512/${pkgid}.png" # reverse dns
    ln -s "/usr/share/icons/hicolor/512x512/${pkgid}.png" "${pkgdir}/usr/share/icons/hicolor/512x512/${appname,,}.png" # lowercase "echo"
    ln -s "/usr/share/icons/hicolor/512x512/${pkgid}.png" "${pkgdir}/usr/share/icons/hicolor/512x512/${appname,,}app.png" # "echoapp"
    ln -s "/usr/share/icons/hicolor/512x512/${pkgid}.png" "${pkgdir}/usr/share/icons/hicolor/512x512/${_pkgname}.png" # "echo-music-player"
}
