# Maintainer: PIWI10 <150927871+PIWI10@users.noreply.github.com>
pkgname=dionysos-glass-bin
pkgver=2026.12.0
_tag="glass-$pkgver"
pkgrel=1
pkgdesc="Discord in a Rust window (fork of Dorion, CEF) with Vencord built in and a frosted glass theme"
arch=('x86_64')
url="https://github.com/PIWI10/dionysos-glass"
license=('GPL-3.0-only')
depends=('gtk3' 'nss' 'alsa-lib' 'mesa' 'libayatana-appindicator' 'libxkbcommon-x11')
optdepends=('xdg-desktop-portal: screen sharing on Wayland'
            'pipewire: PC sound in screen sharing')
provides=('dionysos-glass')
conflicts=('dionysos-glass')
options=('!strip' '!debug')
source=("dionysos-glass-$pkgver.tar.gz::$url/releases/download/$_tag/dionysos-glass-linux-x86_64.tar.gz"
        "dionysos-glass-$pkgver.desktop::https://raw.githubusercontent.com/PIWI10/dionysos-glass/$_tag/packaging/dionysos-glass.desktop")
sha256sums=('5deba1dcc344d490f7a58b496443d42843c47bd9bc2e0d478261bd0bd34f4c66'
            'c1915ce2ed9ef18bef12f28ab209cc139aacdefc53aec4af06918f7dcf902c2d')

package() {
  install -d "$pkgdir/usr/lib" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership dionysos-glass "$pkgdir/usr/lib/dionysos-glass"
  install -Dm644 "$pkgdir/usr/lib/dionysos-glass/dionysos-glass.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/dionysos-glass.png"
  rm "$pkgdir/usr/lib/dionysos-glass/dionysos-glass.png"
  ln -s /usr/lib/dionysos-glass/dionysos-glass "$pkgdir/usr/bin/dionysos-glass"
  install -Dm644 "dionysos-glass-$pkgver.desktop" "$pkgdir/usr/share/applications/dionysos-glass.desktop"
}
