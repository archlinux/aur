# Maintainer: Barakah
#
# Official Cursor Linux build, repackaged for Arch without replacing the
# bundled Electron, ripgrep, or Node. The package name matches this directory
# so the tree can be pushed to the AUR.
#
# Bump pkgver, _commit, and the .deb checksum together, then commit that
# version on its own. releaseTrack=stable can lag the build Cursor offers:
#   https://cursor.com/api/download?platform=linux-x64&releaseTrack=latest
#   https://api2.cursor.sh/updates/api/update/linux-x64/cursor/<version>/stable
#   https://downloads.cursor.com/production/<commit>/linux/x64/deb/amd64/deb/cursor_<version>_amd64.deb

pkgname=grok-cursor-bin
pkgver=3.34.14
pkgrel=1
pkgdesc='The AI Code Editor'
arch=('x86_64')
url='https://cursor.com'
license=('LicenseRef-Proprietary')
depends=(
    gtk3
    libnotify
    nss
    libxss
    libxtst
    xdg-utils
    at-spi2-core
    util-linux-libs
    libsecret
    alsa-lib
    mesa
    libxkbcommon
    libdrm
    hicolor-icon-theme
    libxkbfile
    ca-certificates
)
optdepends=(
    'apparmor: load the shipped userns profile'
)
provides=('cursor')
conflicts=('cursor-bin' 'cursor-nightly-bin' 'cursor-early-access-bin' 'cursor-ide-bin')
options=('!strip' '!debug')
_commit=7150af14776f93fecc5aa6e07b0ad37930f6e921
source=(
    "cursor_${pkgver}_amd64.deb::https://downloads.cursor.com/production/${_commit}/linux/x64/deb/amd64/deb/cursor_${pkgver}_amd64.deb"
    cursor.sh
)
sha256sums=(
    'bf71b413cd5ac66c137f209b07a4aecf2d5582af6f20c6e0c0fc2ffaa2249397'
    '10c7832e987799a01a595290094a8a708b53fb0556bd71399ee4ccb72e1de850'
)
noextract=("cursor_${pkgver}_amd64.deb")

package() {
    bsdtar -O -xf "cursor_${pkgver}_amd64.deb" data.tar.xz \
        | bsdtar -C "${pkgdir}" -xJf -

    # Debian postinst links these commands; pacman never runs that script.
    # One wrapper covers both names so the fontconfig workaround applies.
    install -Dm755 cursor.sh "${pkgdir}/usr/bin/cursor"
    install -Dm755 cursor.sh "${pkgdir}/usr/bin/grok-build"

    # Desktop entries call the Electron binary and would skip the wrapper.
    # Keep the arguments; only the command changes.
    sed -i 's|^Exec=/usr/share/cursor/cursor |Exec=cursor |' \
        "${pkgdir}/usr/share/applications/"*.desktop

    # Arch zsh reads site-functions, not the Debian vendor directory.
    if [[ -d "${pkgdir}/usr/share/zsh/vendor-completions" ]]; then
        mv "${pkgdir}/usr/share/zsh/vendor-completions" \
            "${pkgdir}/usr/share/zsh/site-functions"
    fi

    install -Dm644 "${pkgdir}/usr/share/cursor/resources/app/LICENSE.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
    install -Dm644 "${pkgdir}/usr/share/cursor/resources/app/ThirdPartyNotices.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/ThirdPartyNotices.txt"
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    gzip -dc "${pkgdir}/usr/share/cursor/LICENSES.chromium.html.gz" \
        > "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

    rm -rf "${pkgdir}/usr/share/doc"

    # SUID chrome-sandbox is only needed when user namespaces are unavailable
    # (for example linux-hardened). Stock Arch kernels already provide them.
    if ! { [[ -L /proc/self/ns/user ]] && unshare --user true; }; then
        chmod 4755 "${pkgdir}/usr/share/cursor/chrome-sandbox"
    fi
}
