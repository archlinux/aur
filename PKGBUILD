# Maintainer: Rotko Networks <noc@rotko.net>
pkgname=warlok-bin
pkgver=0.9.7
pkgrel=1
pkgdesc="Free multiplayer arena brawler: knock warlocks into the lava (WC3 Warlocks spirit, free party rave theme)"
arch=('x86_64')
url="https://warlok.xyz"
license=('LicenseRef-proprietary')
provides=('warlok')
conflicts=('warlok')
depends=('webkit2gtk-4.1' 'gtk3' 'libsoup3' 'hicolor-icon-theme')
source=("warlok-linux-x64-$pkgver.tar.gz::https://github.com/rotkonetworks/warlok-releases/releases/download/desktop-v$pkgver/warlok-linux-x64.tar.gz")
sha256sums=('d9f7bb40c5d2f07a7730b47e86175db4fe133cef4fbf40e65b028506014c0895')

package() {
    install -Dm755 "$srcdir/warlok/warlok" "$pkgdir/usr/bin/warlok"
    install -Dm644 "$srcdir/warlok/warlok.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/warlok.png"
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/warlok.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=WARLOK
GenericName=Arena brawler
Comment=Knock warlocks into the lava. Last one standing wins.
Exec=warlok
Icon=warlok
Terminal=false
Categories=Game;ActionGame;
Keywords=warlock;arena;brawler;moba;dota;rave;
StartupWMClass=warlok-app
DESKTOP
}
