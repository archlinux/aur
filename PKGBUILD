# Maintainer: Kevin McNamara (github.com/kjmcnamara1)
# Published by .github/workflows/aur.yml on each GitHub release (`mise run release` sets pkgver;
# the action fills in the checksum). tests/test_packaging.py keeps the dependencies in step with
# `nsh doctor` (deps_table in bin/nsh).
pkgname=neoshell
pkgver=0.1.0
pkgrel=1
pkgdesc='Quickshell desktop shell for niri and umbriel'
arch=('any')
url='https://github.com/kjmcnamara1/neoshell'
license=('MIT')
depends=('quickshell' 'python' 'ttf-jetbrains-mono-nerd')
optdepends=(
  'niri: compositor'
  'umbriel: compositor'
  'wl-clipboard: clipboard, colour picker'
  'cliphist: clipboard history'
  'wtype: clipboard paste'
  'grim: screenshots'
  'satty: screenshot editor'
  'tesseract: screenshot OCR (+ a tesseract-data-* language)'
  'zbar: screenshot QR codes'
  'libqalculate: launcher calculator'
  'fd: launcher file search'
  'matugen: colours from the wallpaper'
  'wlsunset: night light'
  'ddcutil: external monitor brightness'
  'libpulse: per-app volume'
  'jq: per-app volume'
  'curl: weather, speed test'
  'cava: audio visualiser'
  'qrencode: Wi-Fi QR codes'
  'libnotify: notifications from helpers'
  'networkmanager: network, VPN'
  'bluez: Bluetooth'
  'upower: battery'
  'pacman-contrib: update counts'
  'yay: AUR updates'
  'mise: mise tool updates'
  'tailscale: Tailscale'
  'proton-vpn-cli: Proton VPN'
  'greetd: login greeter (sudo /usr/share/neoshell/greeter/install.sh)'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('419f50505f12c190276676758adad0b48b1314f7fd653cc42811b77a539d8603')

package() {
  cd "$pkgname-$pkgver"
  local share="$pkgdir/usr/share/$pkgname"
  install -d "$share" "$pkgdir/usr/bin"
  cp -r bin shell helpers themes templates niri greeter "$share/"
  ln -s "/usr/share/$pkgname/bin/nsh" "$pkgdir/usr/bin/nsh"
  install -Dm644 packaging/neoshell.service "$pkgdir/usr/lib/systemd/user/neoshell.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 helpers/aiquotas/LICENSE "$pkgdir/usr/share/licenses/$pkgname/aiquotas-LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md docs/cli.md docs/config.md
}
