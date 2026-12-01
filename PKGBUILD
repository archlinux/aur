# Maintainer: Chapman <touch65536@gmail.com>

pkgname=spacex-grok-bot
pkgver=1.4.0
pkgrel=1
pkgdesc="Grok Bot (formerly Sand) desktop AI agent by SpaceX with native Wayland auto-detection and Fcitx5 IME support"
arch=('x86_64' 'aarch64')
url="https://cursor.com"
license=('LicenseRef-Proprietary')
provides=('grok-bot' 'sand')
conflicts=(
    'grok-bot'
    'grok-bot-bin'
    'grok-bot-cursor'
    'grok-bot-desktop'
    'grok-bot-desktop-bin'
    'grokbot-linux-port'
    'grokbot-linux-port-bin'
    'sand'
)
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
optdepends=(
    'apparmor: load the shipped grok-bot AppArmor profile'
    'libappindicator-gtk3: system tray icon support'
)
options=(!strip !debug)

source=(
    "grok-bot.sh"
    "LICENSE"
)

_apt_base="https://downloads.cursor.com/aptrepo"
_deb_path_x86_64="pool/grok-bot/g/gr/grok-bot_${pkgver}_amd64.deb"
_deb_path_aarch64="pool/grok-bot/g/gr/grok-bot_${pkgver}_arm64.deb"

source_x86_64=("${pkgname}-${pkgver}-amd64.deb::${_apt_base}/${_deb_path_x86_64}")
source_aarch64=("${pkgname}-${pkgver}-arm64.deb::${_apt_base}/${_deb_path_aarch64}")

noextract=("${pkgname}-${pkgver}-"{amd64,arm64}.deb)

sha256sums=(
    '9763becee4ab47a5c4691ca3417adeda593ff1ffd6d330f0f66fd1c323e8285f'
    '507c54a9c3cab2b2343979b09cf65c96172813b9eac69cf53434e6361215d52b'
)

sha256sums_x86_64=(
    '253f95993d4892ed3fe02a883dd45b130b7b0bdf51e852061d30970b10cd5046'
)
sha256sums_aarch64=(
    '37b1a0d6a2b4dadc0c0a85457fd9f1dbb61f73d08fa83613dc981fe15f46b761'
)

prepare() {
    local _deb_arch
    case "${CARCH}" in
        x86_64) _deb_arch="amd64" ;;
        aarch64) _deb_arch="arm64" ;;
    esac

    rm -f data.tar.*
    bsdtar -xf "${pkgname}-${pkgver}-${_deb_arch}.deb" 'data.tar.*'
}

package() {
    # Extract data from official deb
    bsdtar -xf data.tar.* -C "${pkgdir}"

    # Install custom native Wayland + Fcitx5 launcher wrapper
    install -Dm755 "${srcdir}/grok-bot.sh" "${pkgdir}/usr/bin/grok-bot"
    ln -sf grok-bot "${pkgdir}/usr/bin/sand"
    ln -sf grok-bot "${pkgdir}/usr/bin/${pkgname}"

    # Route desktop entry through the Wayland/IME launcher wrapper
    sed -i 's|^Exec=.*|Exec=/usr/bin/grok-bot -- %U|' \
        "${pkgdir}/usr/share/applications/grok-bot.desktop"

    # Install bundled AppArmor userns profile
    if [[ -f "${pkgdir}/opt/Grok Bot/resources/apparmor-profile" ]]; then
        install -Dm644 "${pkgdir}/opt/Grok Bot/resources/apparmor-profile" \
            "${pkgdir}/etc/apparmor.d/grok-bot"
    fi

    # SUID chrome-sandbox is only required when unprivileged user namespaces are unavailable
    if [[ -f "${pkgdir}/opt/Grok Bot/chrome-sandbox" ]]; then
        if ! { [[ -L /proc/self/ns/user ]] && unshare --user true; } 2>/dev/null; then
            chmod 4755 "${pkgdir}/opt/Grok Bot/chrome-sandbox"
        else
            chmod 0755 "${pkgdir}/opt/Grok Bot/chrome-sandbox"
        fi
    fi

    # Remove Debian-specific changelog directory
    rm -rf "${pkgdir}/usr/share/doc"

    # Install licenses
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    if [[ -f "${pkgdir}/opt/Grok Bot/LICENSE.electron.txt" ]]; then
        install -Dm644 "${pkgdir}/opt/Grok Bot/LICENSE.electron.txt" \
            "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
    fi
    if [[ -f "${pkgdir}/opt/Grok Bot/LICENSES.chromium.html" ]]; then
        install -Dm644 "${pkgdir}/opt/Grok Bot/LICENSES.chromium.html" \
            "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
    fi
}
