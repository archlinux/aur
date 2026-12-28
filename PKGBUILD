# Maintainer: PIWI10 <150927871+PIWI10@users.noreply.github.com>
pkgname=dionysos-bin
pkgver=2026.12.2
_tag="glass-$pkgver"
pkgrel=1
pkgdesc="Discord in a Rust window (fork of Dorion, CEF) with Vencord built in and a frosted glass theme"
arch=('x86_64')
url="https://github.com/PIWI10/dionysos"
license=('GPL-3.0-only')
depends=('gtk3' 'nss' 'alsa-lib' 'mesa' 'libayatana-appindicator' 'libxkbcommon-x11')
optdepends=('xdg-desktop-portal: screen sharing on Wayland'
            'pipewire: PC sound in screen sharing')
provides=('dionysos')
conflicts=('dionysos')
options=('!strip' '!debug')
source=("dionysos-$pkgver.tar.gz::$url/releases/download/$_tag/dionysos-linux-x86_64.tar.gz"
        "dionysos-$pkgver.desktop::https://raw.githubusercontent.com/PIWI10/dionysos/$_tag/packaging/dionysos.desktop")
sha256sums=('4cb98cda20ec3eb4cdc6289ad092b9079694832ea756cde6e6c8eab36e67bbd3'
            'eaedbbd7920c4d25b03bfd739fcef8d0f54e8adbace09c9ce2ee874c48973b6e')

package() {
  install -d "$pkgdir/usr/lib" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership dionysos "$pkgdir/usr/lib/dionysos"
  install -Dm644 "$pkgdir/usr/lib/dionysos/dionysos.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/dionysos.png"
  rm "$pkgdir/usr/lib/dionysos/dionysos.png"
  ln -s /usr/lib/dionysos/dionysos "$pkgdir/usr/bin/dionysos"
  install -Dm644 "dionysos-$pkgver.desktop" "$pkgdir/usr/share/applications/dionysos.desktop"
}
