# Maintainer: falser <zjf_0731@163.com>
# Co-Maintainer: rafaeloledo <rafaeloliveiraledo@gmail.com>
# Co-Maintainer: Olaf Wriggers <olaf@olwig.xyz>

pkgname=grok-bot-bin
pkgver=1.17.1
pkgrel=1
pkgdesc='Grok Bot desktop agent'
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
    hicolor-icon-theme
    alsa-lib
    libappindicator
    libxkbcommon
    libdrm
    mesa
)
makedepends=('python')
optdepends=('apparmor: load the shipped userns profile')
provides=('sand' 'grok-bot')
conflicts=('sand' 'grok-bot' 'grokbot-linux-port' 'grokbot-linux-port-bin')
replaces=('grok-bot')
options=('!strip' '!debug')
_commit=65f5227dc107198b9b1e498aa6e3d16764d57ba7
source=(
    "grok-bot_${pkgver}_amd64.deb::https://downloads.cursor.com/grokbot/stable/${_commit}/linux/x64/grok-bot_${pkgver}_amd64.deb"
    grok-bot.sh
    linux-tray.cjs
    extract-asar.py
)
sha256sums=(
    '92d7883808f0ba2b1c3ba19dc6dad4134b605aff9813876de78c33e357a3510f'
    '9b3cccfada1dbe44ce794177181515aaf328603484327ef72a914234544bfbf8'
    '9ea1f1939677ec7364bc024ec4b87f8873ef41e6b1b5cec407d0a022ca3678f6'
    '86e6a9d2ce60f974c002a0187fdca7f111744ff4a1187dc70ba415fe6c715942'
)
noextract=("grok-bot_${pkgver}_amd64.deb")

package() {
    bsdtar -O -xf "grok-bot_${pkgver}_amd64.deb" data.tar.xz \
        | bsdtar -C "${pkgdir}" -xJf -

    local _res="${pkgdir}/opt/Grok Bot/resources"
    # eskimod reported that the injected tray causes duplicate icons, so this is
    # commented out for now. code and deps stay until verified by pkg users.
    #python "${srcdir}/extract-asar.py" inject-tray \
    #    "${_res}/app.asar" "${_res}/app.asar.unpacked" \
    #    "${srcdir}/linux-tray.cjs"

    # electron-builder now ships an unconfined userns profile. Debian
    # postinst copies it to /etc/apparmor.d; pacman never runs that.
    install -Dm644 "${_res}/apparmor-profile" \
        "${pkgdir}/etc/apparmor.d/${pkgname%-bin}"

    # Debian postinst uses update-alternatives; pacman never runs it.
    install -Dm755 grok-bot.sh "${pkgdir}/usr/bin/grok-bot"
    ln -s grok-bot "${pkgdir}/usr/bin/sand"

    sed -i 's|^Exec=.*|Exec=grok-bot %U|' \
        "${pkgdir}/usr/share/applications/grok-bot.desktop"

    install -Dm644 "${pkgdir}/opt/Grok Bot/LICENSE.electron.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
    install -Dm644 "${pkgdir}/opt/Grok Bot/LICENSES.chromium.html" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

    rm -rf "${pkgdir}/usr/share/doc"

    # SUID chrome-sandbox is only needed when user namespaces are unavailable
    # (e.g. linux-hardened). Stock Arch kernels already provide them.
    if ! { [[ -L /proc/self/ns/user ]] && unshare --user true; }; then
        chmod 4755 "${pkgdir}/opt/Grok Bot/chrome-sandbox"
    fi
}