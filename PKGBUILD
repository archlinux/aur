# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-bin
pkgver=r129.g9018911
pkgrel=1
pkgdesc="A desktop shell for Wayland: a bar and its panels, a launcher, and animated themes"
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
  'power-profiles-daemon: the system power profile following the power mode'
  'greetd: the login screen'
  'sway: hosting the login screen'
  'matugen: theming other apps from the Speshell palette'
  'openconnect: OpenConnect VPN logins'
  'libsecret: remembering VPN passwords in the keyring'
  'grim: screenshot, copy text, and scan code tools'
  'hyprpicker: pick color tool'
  'slurp: area selection for the screenshot, copy text, record, and scan code tools'
  'swappy: annotating screenshots'
  'tesseract: copy text tool (with a tesseract-data package per language)'
  'wf-recorder: record tool'
  'onnxruntime-cpu: local Parakeet dictation on CPU'
  'wtype: pasting copies and dictations into apps, outside Hyprland'
  'zbar: scan code tool'
)
options=('!strip' '!debug')
source=('https://github.com/vcoscrato/speshell/releases/download/r129.g9018911/speshell-r129.g9018911-x86_64.tar.zst')
sha256sums=('ae26a3c5ca596ee86ef1fa6ded867edc1162322da66ac822545f3aa9ba5d58a7')

package() {
  cp -a usr "$pkgdir/"
}
