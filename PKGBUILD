# Maintainer: Guru <anjanaya@gmail.com>
pkgname=gora-desktop-bin
_pkgname=gora-desktop
pkgver=0.0.114
pkgrel=1
pkgdesc="Desktop workspace for AI agents (Claude Code, Codex and others): chats, projects, notes and server in one window"
arch=('x86_64')
url="https://github.com/coytx/gora"
license=('AGPL-3.0-only')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core'
         'util-linux-libs' 'libsecret' 'alsa-lib' 'hicolor-icon-theme')
optdepends=('libappindicator-gtk3: tray icon')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.deb::https://github.com/coytx/gora/releases/download/v${pkgver}/Gora-${pkgver}-linux-amd64.deb"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/coytx/gora/v${pkgver}/LICENSE")
noextract=("LICENSE-${pkgver}")
sha256sums=('5741011551c6d9e5518bd9b678d34c24b16f778d8987d3660258284511b68afa'
            '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')

package() {
    bsdtar -xf "${srcdir}/data.tar.xz" -C "${pkgdir}"

    # postinst equivalent: Arch kernels have user namespaces, so no SUID sandbox
    chmod 0755 "${pkgdir}/opt/Gora/chrome-sandbox"
    # Upstream starts in Russian whatever the system locale is. Follow the system language
    # (same mapping as upstream's localeFromTag) unless GORA_UI_LANG is already set.
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/gora-desktop" <<'EOF'
#!/bin/sh
if [ -z "${GORA_UI_LANG}" ]; then
    lang=${LC_ALL:-${LC_MESSAGES:-${LANG}}}
    lang=${lang%%_*}
    lang=${lang%%.*}
    case "${lang}" in
        ru|en|de|fr|es|it|pt|pl|nl|uk|cs|sv) GORA_UI_LANG=${lang} ;;
        be|kk) GORA_UI_LANG=ru ;;
        *) GORA_UI_LANG=en ;;
    esac
    export GORA_UI_LANG
fi
exec /opt/Gora/gora-desktop "$@"
EOF
    sed -i 's|^Exec=/opt/Gora/gora-desktop|Exec=/usr/bin/gora-desktop|' "${pkgdir}/usr/share/applications/gora-desktop.desktop"

    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
