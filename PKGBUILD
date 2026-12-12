# Maintainer: eugene0923
pkgname=keydex-wayland-bin
pkgver=2.0.0rc.1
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
_version=${pkgver/rc/-rc}
source=("$url/releases/download/v$_version/keydex-$_version-linux-x86_64.tar.gz")
sha256sums=('b3a9b189e574da2f3b3d8d38373532a350cd7bf629933bf2c486571ebfe89bb0')

package() {
    cd "keydex-$_version"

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
