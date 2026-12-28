# Maintainer: Robert Holak <rholak@users.noreply.github.com>
# The whole Whelk desktop: an empty package that pulls in the parts, and the
# standard Arch tools that the shell's menus, panels and keys use.

pkgname='whelk'
pkgver=1.0.0
pkgrel=2
pkgdesc='The Whelk desktop for Hyprland: shell, wallpapers and the tools they use'
arch=('any')
url='https://github.com/whelk-desktop/whelk-pkgs'
license=('MIT')
depends=(
  'whelk-shell'
  'whelk-backgrounds'
  # screenshots, recording, text and QR capture, color picker
  'omasnap' 'grim' 'slurp' 'hyprpicker' 'gpu-screen-recorder' 'ffmpeg' 'tesseract-data-eng' 'zbar'
  'wl-clipboard'
  # sound, brightness, night light, Bluetooth, battery
  'libpulse' 'brightnessctl' 'hyprsunset' 'bluez' 'bluez-utils' 'upower' 'power-profiles-daemon'
  # package picker, activity monitor, About window
  'fzf' 'btop' 'fastfetch'
  'xdg-user-dirs'
)
optdepends=(
  'foot: terminal for Super+Enter (or alacritty, ghostty, kitty)'
  'nautilus: file manager (or any other)'
  'networkmanager: network panel and Wi-Fi'
  'fwupd: firmware updates'
)
