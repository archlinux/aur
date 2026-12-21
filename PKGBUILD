# Maintainer: TheHolyVeil <viewerofall>
#
# theia-bare: the Theia compositor without the shell, for people who bring their
# own bar, notifications and lock screen (waybar, mako, hyprlock, ...) or run
# DankMaterialShell. Same code as theia-de-git, built without the `shell` feature:
# a smaller binary and no PAM dependency. Installs side by side with theia-de-git.
pkgname=theia-de-bare-git
epoch=1
pkgver=1.1.1.r0.gd0cfdee
pkgrel=1
pkgdesc='Theia Wayland compositor, no shell (bring your own bar)'
arch=('x86_64')
url='https://github.com/Aion-Kosmos/TheiaDE'
license=('GPL-3.0-only')
depends=('libinput' 'libdrm' 'mesa' 'seatd' 'systemd-libs' 'libxkbcommon' 'expat')
makedepends=('git' 'rust' 'pkgconf')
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
  cargo build --release --frozen -p theia --no-default-features --bin theia-bare
}

package() {
  cd "${pkgname}"
  install -Dm755 target/release/theia-bare "${pkgdir}/usr/bin/theia-bare"
  install -Dm755 dist/theia-bare-session "${pkgdir}/usr/bin/theia-bare-session"
  install -Dm644 dist/theia-bare.desktop "${pkgdir}/usr/share/wayland-sessions/theia-bare.desktop"
  install -Dm644 dist/theia-bare-portals.conf \
    "${pkgdir}/usr/share/xdg-desktop-portal/theia-bare-portals.conf"
  install -Dm644 dist/PACKAGES.md "${pkgdir}/usr/share/doc/${pkgname}/PACKAGES.md"
  install -Dm644 TRADEMARK.md "${pkgdir}/usr/share/licenses/${pkgname}/TRADEMARK.md"
  # No /usr/share/theia-bare/config.toml on purpose: its presence would stop
  # the first-run starter config (and the keybind help) from happening.
}
