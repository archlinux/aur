# Maintainer: PIWI10 <150927871+PIWI10@users.noreply.github.com>
pkgname=dionysos-glass-bin
pkgver=7.1.0.r5
_tag="glass-${pkgver/.r/-r}"
pkgrel=1
pkgdesc="Discord in a Rust window (fork of Dorion, CEF) with Vencord built in and a frosted glass theme"
arch=('x86_64')
url="https://github.com/PIWI10/dionysos-glass"
license=('GPL-3.0-only')
depends=('gtk3' 'nss' 'alsa-lib' 'mesa' 'libayatana-appindicator' 'libxkbcommon-x11')
optdepends=('xdg-desktop-portal: screen sharing on Wayland')
provides=('dionysos-glass')
conflicts=('dionysos-glass')
options=('!strip' '!debug')
source=("dionysos-glass-$pkgver.tar.gz::$url/releases/download/$_tag/dionysos-glass-linux-x86_64.tar.gz"
        "dionysos-glass-$pkgver.desktop::https://raw.githubusercontent.com/PIWI10/dionysos-glass/$_tag/packaging/dionysos-glass.desktop")
sha256sums=('906525ad7001d3eee38389217474355cfda468e462bc0561e4c512fd1da40091'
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
