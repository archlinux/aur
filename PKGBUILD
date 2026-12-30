# Maintainer: Fred Mitchell <fred at atomlogik dot de>

pkgname=powerdeck-bin
_name=${pkgname%-bin}
pkgver=0.1.5.0
# Arch replaces C libraries all the time. When one that PowerDeck uses breaks
# its ABI, rebuild: make aur-bin-publish BIN_PKGREL=<next>
pkgrel=1
pkgdesc="Set up and run Elgato Stream Decks, with animated keys and a GTK window (already built)"
arch=('x86_64')
url="https://github.com/flajann2/powerdeck"
license=('MIT')
depends=('cairo' 'fontconfig' 'glib2' 'glibc' 'gmp' 'gtk4' 'hicolor-icon-theme'
         'hidapi' 'librsvg' 'libwebp' 'libxkbcommon' 'pango' 'wayland'
         'zeromq' 'zlib')
optdepends=('wtype: characters not on your keyboard layout, in Hyprland and Sway'
            'xdotool: keystrokes in X11'
            'xorg-xprop: pages for applications in X11')
provides=("$_name=$pkgver")
conflicts=("$_name")
options=('!debug' '!strip')
# What the powerdeck package builds, put on the release by `make bin-upload`
source=("$url/releases/download/v$pkgver/$_name-$pkgver-$pkgrel-linux-x86_64.tar.gz")
# Filled in by `make aur-bin-prepare`
sha256sums=('a6d7199e5c8402b497029717961e5d6670ff09a15ab65599625c34aed9fb04e6')

package() {
    cp -a "$_name-$pkgver-$pkgrel-linux-x86_64/usr" "$pkgdir/"
    # Arch looks for licences under the package's own name.
    mv "$pkgdir/usr/share/licenses/$_name" "$pkgdir/usr/share/licenses/$pkgname"
}
