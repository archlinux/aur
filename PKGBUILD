# Maintainer: TheHolyVeil <viewerofall>
#
# Theia, the full desktop: compositor plus shell (bar, launcher, notifications,
# OSD, settings, lock screen, polkit agent). For the compositor alone see
# theia-de-bare-git; the two install side by side and show up as two sessions.
pkgname=theia-de-git
epoch=1
pkgver=1.1.1.r0.gd0cfdee
pkgrel=1
pkgdesc='Theia Wayland compositor and desktop shell'
arch=('x86_64')
url='https://github.com/Aion-Kosmos/TheiaDE'
license=('GPL-3.0-only')
depends=('libinput' 'libdrm' 'mesa' 'seatd' 'systemd-libs' 'libxkbcommon' 'expat' 'pam')
makedepends=('git' 'rust' 'pkgconf')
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
source=("${pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen -p theia
}

package() {
  cd "${pkgname}"
  install -Dm755 target/release/theia "${pkgdir}/usr/bin/theia"
  install -Dm755 dist/theia-session "${pkgdir}/usr/bin/theia-session"
  install -Dm644 dist/theia.desktop "${pkgdir}/usr/share/wayland-sessions/theia.desktop"
  install -Dm644 dist/theia-portals.conf \
    "${pkgdir}/usr/share/xdg-desktop-portal/theia-portals.conf"
  install -Dm644 crates/theia-lock/dist/pam.d/theia-lock "${pkgdir}/etc/pam.d/theia-lock"
  install -Dm644 dist/PACKAGES.md "${pkgdir}/usr/share/doc/${pkgname}/PACKAGES.md"
  install -Dm644 TRADEMARK.md "${pkgdir}/usr/share/licenses/${pkgname}/TRADEMARK.md"
}
