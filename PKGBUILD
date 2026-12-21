# Maintainer: TheHolyVeil <viewerofall>
#
# Theia, the full desktop: compositor plus shell (bar, launcher, notifications,
# OSD, settings, lock screen, polkit agent), from the prebuilt release binary.
# Built from source instead: theia-de-git. Compositor only: theia-de-bare-bin.
# Installs side by side with theia-de-bare-bin; conflicts with theia-de-git.
pkgname=theia-de-bin
pkgver=1.1.1
pkgrel=1
pkgdesc='Theia Wayland compositor and desktop shell (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/Aion-Kosmos/TheiaDE'
license=('GPL-3.0-only')
depends=('libinput' 'mesa' 'seatd' 'systemd-libs' 'libxkbcommon' 'pam')
optdepends=(
  'xdg-desktop-portal: file choosers and screen sharing'
  'xdg-desktop-portal-gtk: file chooser and app chooser'
  'xdg-desktop-portal-wlr: screen sharing and screenshots'
  'pipewire: audio and screen sharing'
  'wireplumber: audio session manager'
  'polkit: privilege prompts'
  'xorg-xwayland: X11 application support'
  'ttf-jetbrains-mono-nerd: bar and shell icons'
)
backup=('etc/pam.d/theia-lock')
provides=("theia-de=${pkgver}")
conflicts=('theia-de')
options=('!strip')
_raw="https://raw.githubusercontent.com/Aion-Kosmos/TheiaDE/v${pkgver}"
_rel="${url}/releases/download/v${pkgver}"
source=(
  "${pkgname}-${pkgver}-session::${_raw}/dist/theia-session"
  "${pkgname}-${pkgver}.desktop::${_raw}/dist/theia.desktop"
  "${pkgname}-${pkgver}-portals.conf::${_raw}/dist/theia-portals.conf"
  "${pkgname}-${pkgver}-lock.pam::${_raw}/crates/theia-lock/dist/pam.d/theia-lock"
  "${pkgname}-${pkgver}-PACKAGES.md::${_raw}/dist/PACKAGES.md"
  "${pkgname}-${pkgver}-TRADEMARK.md::${_raw}/TRADEMARK.md"
)
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_rel}/theia-host-x86_64-unknown-linux-gnu")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_rel}/theia-host-aarch64-unknown-linux-gnu")
sha256sums=('c3878841130d1c3a7d6b5223f2964de7f6fd4d9351dbeadf4ea8eb8ec418af3f'
            '1586ad6824f2d512a07c21f73c20378f775d7bc8ac4c8715e006320fb3867f0c'
            '464afb8f435f0310a66691d7f850f7b01655f9c0a162c456f0a1584842fd0beb'
            'a151ba7aebf73e8ce7ea1fb1d7df821e038c1a4ea32ad97061e118c6cdaca45b'
            '9facdc3576eb17b711f969cee67731f1cfb2e931042da2cfd5fb855d65291ba8'
            'e547920853d2e190e2627e9d622ce5ad8bda50524fecfc670a167b8cf936c5cb')
sha256sums_x86_64=('e82e327414845910864cb6479796023e49a8e48cf657410d6d31f17cf9686fd8')
sha256sums_aarch64=('452d80b6869fa97325adb1709351ff032d4c445e5f04bfe9a8acdda754265ba6')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/theia-host"
  ln -s theia-host "${pkgdir}/usr/bin/theia"
  install -Dm755 "${pkgname}-${pkgver}-session" "${pkgdir}/usr/bin/theia-session"
  install -Dm644 "${pkgname}-${pkgver}.desktop" "${pkgdir}/usr/share/wayland-sessions/theia.desktop"
  install -Dm644 "${pkgname}-${pkgver}-portals.conf" \
    "${pkgdir}/usr/share/xdg-desktop-portal/theia-portals.conf"
  install -Dm644 "${pkgname}-${pkgver}-lock.pam" "${pkgdir}/etc/pam.d/theia-lock"
  install -Dm644 "${pkgname}-${pkgver}-PACKAGES.md" "${pkgdir}/usr/share/doc/${pkgname}/PACKAGES.md"
  install -Dm644 "${pkgname}-${pkgver}-TRADEMARK.md" "${pkgdir}/usr/share/licenses/${pkgname}/TRADEMARK.md"
}
