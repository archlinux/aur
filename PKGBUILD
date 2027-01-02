# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-bin
pkgver=r148.g4ed21ad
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
  'glib2'
  'glibc'
  'gst-plugin-va'
  'gst-plugins-bad-libs'
  'gst-plugins-base'
  'gst-plugins-base-libs'
  'gst-plugins-good'
  'gst-plugins-ugly'
  'gstreamer'
  'jq'
  'libglvnd'
  'libxkbcommon'
  'mesa'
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
  'tesseract: copy text tool (with a tesseract-data package per language)'
  'wtype: pasting copies and dictations into apps, outside Hyprland'
)
options=('!strip' '!debug')
source=('https://github.com/vcoscrato/speshell/releases/download/r148.g4ed21ad/speshell-r148.g4ed21ad-x86_64.tar.zst')
sha256sums=('505c001b7e1936b71bc9fbf3d4a1eb393e9979cd0b3b71a5c1f9ea14b267a7e1')

package() {
  cp -a usr "$pkgdir/"
}
