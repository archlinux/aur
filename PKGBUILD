# Maintainer: spl1ce0
# Contributor: petrouil

# Upstream update feed (provides latest version and commit hash):
#   https://api2.cursor.sh/updates/api/update/linux-x64/sand/0.0.0/00000000-0000-0000-0000-000000000000/stable

pkgname=grok-bot
pkgver=1.15.1
pkgrel=1
_commit=09441e5c0e28313d0bb280cd4c7a2658e9d1916b
pkgdesc='Grok Bot desktop app (official upstream build)'
arch=('x86_64' 'aarch64')
url='https://grok.com/product/bot'
license=('LicenseRef-Proprietary')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'gtk3'
    'hicolor-icon-theme'
    'libdrm'
    'libnotify'
    'libsecret'
    'libxkbcommon'
    'libxss'
    'libxtst'
    'mesa'
    'nss'
    'util-linux-libs'
    'xdg-utils'
)
optdepends=('apparmor: load the shipped userns profile')

conflicts=(
    'sand'
    'grok-bot-bin'
    'grok-bot-desktop-bin'
    'grok-bot-unmodified'
    'grokbot-linux-port'
    'grokbot-linux-port-bin'
    'spacex-grok-bot'
)
options=('!strip' '!debug')
source=('grok-bot.sh')
source_x86_64=("${pkgname}_${pkgver}_amd64.deb::https://downloads.cursor.com/grokbot/stable/${_commit}/linux/x64/${pkgname}_${pkgver}_amd64.deb")
source_aarch64=("${pkgname}_${pkgver}_arm64.deb::https://downloads.cursor.com/grokbot/stable/${_commit}/linux/arm64/${pkgname}_${pkgver}_arm64.deb")
noextract=(
    "${pkgname}_${pkgver}_amd64.deb"
    "${pkgname}_${pkgver}_arm64.deb"
)
sha256sums=('b7de857d8eba06cb9c71ac38ec0032beefac0956b405f2c7be88cecf0cf5c1fa')
sha256sums_x86_64=('b45cc135f86662a7bd56902135ed4c15b3183a482268bd23524ce1258609f740')
sha256sums_aarch64=('c46b4f03a2d2dcd36388f424bd3b5b2816e7712091caf555d631991dfec5e7b6')

package() {
    local _deb_arch
    case "${CARCH}" in
        x86_64)  _deb_arch="amd64" ;;
        aarch64) _deb_arch="arm64" ;;
    esac

    bsdtar -O -xf "${srcdir}/${pkgname}_${pkgver}_${_deb_arch}.deb" data.tar.xz \
        | bsdtar -C "${pkgdir}" -xJf -

    # Install launcher wrapper (Debian postinst uses update-alternatives)
    install -Dm755 "${srcdir}/grok-bot.sh" "${pkgdir}/usr/bin/grok-bot"
    ln -s grok-bot "${pkgdir}/usr/bin/sand"

    # Install bundled AppArmor profile (Debian postinst copies it to /etc/apparmor.d)
    install -Dm644 "${pkgdir}/opt/Grok Bot/resources/apparmor-profile" \
        "${pkgdir}/etc/apparmor.d/grok-bot"

    # Install bundled Electron/Chromium licenses
    install -Dm644 "${pkgdir}/opt/Grok Bot/LICENSE.electron.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
    install -Dm644 "${pkgdir}/opt/Grok Bot/LICENSES.chromium.html" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

    # Remove Debian-specific changelog directory
    rm -rf "${pkgdir}/usr/share/doc"

    # SUID chrome-sandbox is only needed when unprivileged user namespaces are unavailable
    if ! { [[ -L /proc/self/ns/user ]] && unshare --user true; }; then
        chmod 4755 "${pkgdir}/opt/Grok Bot/chrome-sandbox"
    fi
}
