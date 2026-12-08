# Maintainer: Zan Skamljic <zan.skamljic@gmail.com>

_pkgname=tde-session
pkgname=tde-session-bin
pkgver=0.4.2
pkgrel=1
pkgdesc='The TDE desktop session: a wlroots compositor, overview, bar, lock screen and settings'
arch=(x86_64)
url='https://github.com/zskamljic/tde-session'
license=(GPL-3.0-or-later)
depends=(
  gdk-pixbuf2
  glibc
  layer-shell-qt
  libcanberra
  libdrm
  libgcc
  libglvnd
  libinput
  libpulse
  libsecret
  libstdc++
  'libtde>=0.4.0'
  libxkbcommon
  lua
  mesa
  openssh
  pam
  pango
  pixman
  polkit-qt6
  qt6-base
  qt6-wayland
  sound-theme-freedesktop
  systemd
  wayland
  wlroots0.20
  xdg-desktop-portal
  xdg-desktop-portal-gtk
  xdg-desktop-portal-wlr
)
optdepends=(
  'tde-ariadne: the file manager, which picks files for other programs too'
  'xorg-xwayland: X11 programs'
  'wayvnc: reaching the desktop from another computer or a phone'
  'networkmanager: networks and Wi-Fi in the bar and the settings'
  'bluez: Bluetooth in the bar and the settings'
  'upower: the battery, and suspending sooner on it'
  'power-profiles-daemon: the power mode'
  'pipewire-pulse: sound, with its volume in the bar'
  'gnome-keyring: remembering the passphrases of SSH keys'
  'fprintd: unlocking the screen with a finger'
  'brightnessctl: the keyboard light keys, where the keyboard does not change it itself'
  'greetd: Charon, the login screen'
  'accountsservice: names and pictures of people on the login screen'
  'xorg-xinit: X11 sessions from the login screen'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Built by the release workflow of the sources' repository, from the tag.
source=("$_pkgname-$pkgver-x86_64.tar.zst::$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64.tar.zst")
noextract=("$_pkgname-$pkgver-x86_64.tar.zst")
sha256sums=('035b70ddbfdf9607450f53ee39c5787f0574c7d68b3e8ba1433be09c5746400b')

package() {
  bsdtar -xf "$_pkgname-$pkgver-x86_64.tar.zst" -C "$pkgdir"
}
