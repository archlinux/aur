# Maintainer: TheHolyVeil <viewerofall>
#
# theia-bare: the Theia compositor without the shell, for people who bring their
# own bar, notifications and lock screen (waybar, mako, hyprlock, ...) or run
# DankMaterialShell. The prebuilt release binary of theia-de-bare-git: a smaller
# binary and no PAM dependency. Installs side by side with theia-de-bin.
pkgname=theia-de-bare-bin
pkgver=1.1.1
pkgrel=1
pkgdesc='Theia Wayland compositor, no shell (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/Aion-Kosmos/TheiaDE'
license=('GPL-3.0-only')
depends=('libinput' 'mesa' 'seatd' 'systemd-libs' 'libxkbcommon')
optdepends=(
  'xdg-desktop-portal: file choosers and screen sharing'
  'xdg-desktop-portal-gtk: file chooser and app chooser'
  'xdg-desktop-portal-wlr: screen sharing and screenshots'
  'pipewire: audio and screen sharing'
  'wireplumber: audio session manager'
  'polkit: privilege prompts (run your own agent)'
  'xorg-xwayland: X11 application support'
  'waybar: a status bar'
  'mako: notifications'
  'hyprlock: a lock screen (any ext-session-lock locker works)'
)
provides=("theia-de-bare=${pkgver}")
conflicts=('theia-de-bare')
options=('!strip')
_raw="https://raw.githubusercontent.com/Aion-Kosmos/TheiaDE/v${pkgver}"
_rel="${url}/releases/download/v${pkgver}"
source=(
  "${pkgname}-${pkgver}-session::${_raw}/dist/theia-bare-session"
  "${pkgname}-${pkgver}.desktop::${_raw}/dist/theia-bare.desktop"
  "${pkgname}-${pkgver}-portals.conf::${_raw}/dist/theia-bare-portals.conf"
  "${pkgname}-${pkgver}-PACKAGES.md::${_raw}/dist/PACKAGES.md"
  "${pkgname}-${pkgver}-TRADEMARK.md::${_raw}/TRADEMARK.md"
)
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_rel}/theia-bare-x86_64-unknown-linux-gnu")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_rel}/theia-bare-aarch64-unknown-linux-gnu")
sha256sums=('17e1be06d558d3d9c43839345a662d1bd95197293e2d30e09bc9dacf17d9b8c0'
            '2fc2630f8c1d2c29c8cfa702883b41ebce9cefcca51ba663f475c33e0e9a9d16'
            'fa4274444f617c398219ca943b76dcdaa9276cb7a3d00be99a7e1ea18dbb845d'
            '9facdc3576eb17b711f969cee67731f1cfb2e931042da2cfd5fb855d65291ba8'
            'e547920853d2e190e2627e9d622ce5ad8bda50524fecfc670a167b8cf936c5cb')
sha256sums_x86_64=('96765f7948777a859c93556177f90c1fa12e67749f92c4f51537d8641d912135')
sha256sums_aarch64=('b365ed2a2bc5c726883a21af02cae9a437f3118f595aee037d32c631b2f1ba93')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/theia-bare"
  install -Dm755 "${pkgname}-${pkgver}-session" "${pkgdir}/usr/bin/theia-bare-session"
  install -Dm644 "${pkgname}-${pkgver}.desktop" \
    "${pkgdir}/usr/share/wayland-sessions/theia-bare.desktop"
  install -Dm644 "${pkgname}-${pkgver}-portals.conf" \
    "${pkgdir}/usr/share/xdg-desktop-portal/theia-bare-portals.conf"
  install -Dm644 "${pkgname}-${pkgver}-PACKAGES.md" "${pkgdir}/usr/share/doc/${pkgname}/PACKAGES.md"
  install -Dm644 "${pkgname}-${pkgver}-TRADEMARK.md" "${pkgdir}/usr/share/licenses/${pkgname}/TRADEMARK.md"
  # No /usr/share/theia-bare/config.toml on purpose: its presence would stop
  # the first-run starter config (and the keybind help) from happening.
}
