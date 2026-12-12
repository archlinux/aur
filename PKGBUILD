# Maintainer: eugene0923
pkgname=keydex-wayland-bin
pkgver=2.0.0
pkgrel=1
pkgdesc='Keyboard-driven pointer navigation and Vim-style text selection for Hyprland and Sway'
arch=('x86_64')
url='https://github.com/command-z-z/keydex'
license=('MIT')
depends=('at-spi2-core' 'cairo' 'glib2' 'glibc>=2.39' 'libgcc' 'libxkbcommon')
optdepends=(
    'hyprland: monitor and window detection with hyprctl, as an alternative to Sway'
    'sway: monitor and window detection with swaymsg, as an alternative to Hyprland'
    'grim: screenshots for visual hints and Vim mode'
    'tesseract: text recognition for hints and Vim mode'
    'tesseract-data-chi_sim: Simplified Chinese OCR'
    'tesseract-data-eng: English OCR'
    'wl-clipboard: copy and paste in Vim mode'
    'wtype: editing text in the focused application'
    'libnotify: optional desktop notifications via notify-send hooks'
)
provides=("keydex-wayland=$pkgver")
conflicts=('keydex-wayland' 'keydex-bin' 'keydex')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/keydex-$pkgver-linux-x86_64.tar.gz")
sha256sums=('4d16731aca7d206ef13765004b3159f11487b6f87de1fb3f2a8f449bad4cdd1e')

package() {
    cd "keydex-$pkgver"

    install -Dm755 keydex "$pkgdir/usr/bin/keydex"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE LICENSE-NERU THIRD-PARTY-NOTICES

    local docdir="$pkgdir/usr/share/doc/keydex"
    install -Dm644 -t "$docdir" README*.md CHANGELOG.md
    ln -s "../../licenses/$pkgname/LICENSE" "$docdir/LICENSE"
    ln -s "../../licenses/$pkgname/LICENSE-NERU" "$docdir/LICENSE-NERU"
    cp -r docs "$docdir/"
    install -Dm644 -t "$docdir/examples" examples/*
    sed -i 's|^local keydex = .*|local keydex = "/usr/bin/keydex"|' "$docdir/examples/hyprland.lua"
    sed -i 's|%h/.local/bin/keydex|/usr/bin/keydex|g' "$docdir/examples/keydex.service"
    install -Dm644 "$docdir/examples/keydex.service" "$pkgdir/usr/lib/systemd/user/keydex.service"
}
