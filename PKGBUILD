# SPDX-FileCopyrightText: 2026 Michael Picht <mipi@fsfe.org>
#
# SPDX-License-Identifier: GPL-3.0-or-later

# Maintainer: Michael Picht <mipi@fsfe.org>

_pkgorg=git.nerdstuff.org/mipi
pkgname=nerdic
pkgver=0.2.2
pkgrel=2
pkgdesc="Lean desktop interface for Hyprland: bar, system menu and settings"
arch=(
  x86_64
)
url="https://${_pkgorg}/${pkgname}/"
license=(GPL-3.0-or-later)
source=("${pkgname}-${pkgver}.tar.gz::https://${_pkgorg}/${pkgname}/archive/${pkgver}.tar.gz")
sha256sums=('4c52b9b0b3d23a333c928ad70ddc9f90d28be2f10b688cda2e69494ca049049d')
depends=(
  adw-gtk-theme
  adwaita-fonts
  adwaita-icon-theme
  brightnessctl
  cliphist
  foot
  grim
  gtk4
  gtk4-layer-shell
  hypridle
  hyprland
  hyprlock
  hyprpaper
  hyprsunset
  libappindicator
  libnotify
  libpulse
  librsvg
  lua
  mako
  org.freedesktop.secrets
  papirus-icon-theme
  pipewire
  playerctl
  polkit
  slurp
  udiskie
  util-linux
  wireplumber
  wl-clipboard
  xdg-desktop-portal-gtk
  xdg-desktop-portal-hyprland
  xdg-terminal-exec
  xdg-user-dirs
  xkeyboard-config
  xorg-xhost
  xsettingsd
)
optdepends=(
  'avahi: finding printers in the network'
  'bluez: Bluetooth devices'
  'btop: diagnosis of load and temperature'
  'cups: printers'
  'fastfetch: diagnosis, overview of hardware and versions'
  'gcr-4: SSH agent that stores passphrases in the keyring'
  'gnome-calculator: calculations in the launcher'
  'gnome-calendar: events in the launcher'
  'gnome-contacts: contacts in the launcher'
  'gnome-keyring: recommended keyring, unlocked at login'
  'nautilus: recommended file manager'
  'ncdu: diagnosis of disk usage'
  'networkmanager: network indicator'
  'nm-connection-editor: fixed addresses and new VPNs'
  'pipewire-pulse: volume indicator'
  'power-profiles-daemon: power profiles in the system menu'
  'system-config-printer: setting up printers'
  'systemctl-tui: diagnosis of services and their messages'
  'upower: battery indicator'
  'wike: Wikipedia articles in the launcher'
)
makedepends=(
  cargo
  make
)
options=(
  !debug
  !lto
)

prepare() {
  cd "${pkgname}" || return
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}" || return
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  make BUILD_FLAGS=--frozen
}

check() {
  cd "${pkgname}" || return
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "${pkgname}" || return
  make DESTDIR="$pkgdir" install
}
