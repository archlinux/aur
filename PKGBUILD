# Maintainer: Barakah
#
# Official Cursor Linux build, repackaged for Arch without replacing the
# bundled Electron, ripgrep, or Node. The package name matches this directory
# so the tree can be pushed to the AUR.
#
# Bump pkgver, _commit, and the .deb checksum together, then commit that
# version on its own. The stable download feed carries the release commit:
#   https://cursor.com/api/download?platform=linux-x64&releaseTrack=stable
#   https://downloads.cursor.com/production/<commit>/linux/x64/deb/amd64/deb/cursor_<version>_amd64.deb

pkgname=grok-cursor-bin
pkgver=3.33.38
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
_commit=a8bfc87b85413db79ee7568771c0de26b85f5150
source=(
    "cursor_${pkgver}_amd64.deb::https://downloads.cursor.com/production/${_commit}/linux/x64/deb/amd64/deb/cursor_${pkgver}_amd64.deb"
    cursor.sh
)
sha256sums=(
    'e033b435e9b7e89fb72bada31112166d2c7236bab5ff000c42ff006b7b828b23'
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

    # Desktop entries call /usr/share/cursor/grokbuild and would skip the wrapper.
    # Keep the arguments; only the command changes.
    sed -i 's|/usr/share/cursor/grokbuild|grok-build|g' \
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
    install -Dm644 "${pkgdir}/usr/share/cursor/LICENSES.chromium.html" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

    rm -rf "${pkgdir}/usr/share/doc"

    # SUID chrome-sandbox is only needed when user namespaces are unavailable
    # (for example linux-hardened). Stock Arch kernels already provide them.
    if ! { [[ -L /proc/self/ns/user ]] && unshare --user true; }; then
        chmod 4755 "${pkgdir}/usr/share/cursor/chrome-sandbox"
    fi
}
