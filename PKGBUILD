# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>
pkgname=speshell-bin
pkgver=r72.g86b1417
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
source=('https://github.com/vcoscrato/speshell/releases/download/r72.g86b1417/speshell-r72.g86b1417-x86_64.tar.zst')
sha256sums=('0eadad09104872564599de3458b46fac37f834db17a1475d4f084cc15c6dcca6')

package() {
  cp -a usr "$pkgdir/"
}
