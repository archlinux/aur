# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-bin
pkgver=r67.g918c76f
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
  'hyprland: workspaces in the bar, the Displays panel, and turning the displays off on idle'
  'hyprshutdown: closing apps gracefully on logging out of Hyprland'
  'tailscale: Tailscale in the Network panel'
  'power-profiles-daemon: the system power profile following the power mode'
  'greetd: the login screen'
  'sway: minimal compositor for the login screen'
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
  'whisper-cpp: dictation with Whisper models or a language list'
  'wl-clipboard: fallback copying on compositors without data control'
  'wtype: dictation tool, typing the text'
  'zbar: scan code tool'
)
options=('!strip' '!debug')
source=('https://github.com/vcoscrato/speshell/releases/download/r68.g4b1a91a/speshell-r67.g918c76f-x86_64.tar.zst')
sha256sums=('449bed1983050ce96e9e961d529f0e9144eabe6b8614def3293721f09ab25e47')

package() {
  cp -a usr "$pkgdir/"
}
