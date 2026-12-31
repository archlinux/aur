# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-bin
pkgver=r146.g6422906
pkgrel=1
pkgdesc="A desktop shell for Wayland: a bar, a dashboard, a launcher and animated themes"
url="https://github.com/vcoscrato/speshell"
arch=(
  'x86_64'
)
license=(
  'GPL-3.0-only'
)
provides=(
  'speshell'
)
conflicts=(
  'speshell'
)
depends=(
  'bash'
  'bluez'
  'coreutils'
  'curl'
  'diffutils'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'jq'
  'libglvnd'
  'libxkbcommon'
  'networkmanager'
  'openssl'
  'pam'
  'pipewire'
  'pipewire-pulse'
  'polkit'
  'systemd'
  'upower'
  'util-linux'
  'wayland'
  'wireplumber'
  'xdg-utils'
  'speshell-system-bin'
)
optdepends=(
  'hyprland: workspaces, window switching, the Displays panel, keyboard layouts, turning the displays off on idle, and hosting the login screen'
  'hyprshutdown: closing apps gracefully on logging out of Hyprland'
  'tailscale: Tailscale in the Network panel'
  'udisks2: opening and ejecting USB drives'
  'power-profiles-daemon: the system power profile following the power mode'
  'greetd: the login screen'
  'sway: hosting the login screen'
  'matugen: theming other apps from the Speshell palette'
  'openconnect: OpenConnect VPN logins'
  'libsecret: remembering VPN passwords in the keyring'
  'gpu-screen-recorder: record and clip tools'
  'tesseract: copy text tool (with a tesseract-data package per language)'
  'wtype: pasting copies and dictations into apps, outside Hyprland'
)
options=('!strip' '!debug')
source=('https://github.com/vcoscrato/speshell/releases/download/r146.g6422906/speshell-r146.g6422906-x86_64.tar.zst')
sha256sums=('2961c0835f2503e3cf1041bdc4d04ab6465d4552afcd008fd6cb8f839259cc49')

package() {
  cp -a usr "$pkgdir/"
}
