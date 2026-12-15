# Maintainer: Harsh Sharma <harsh@codelif.in>

pkgname=pawbar-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Status bar made of kitty windows (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/nekorg/pawbar'
license=('BSD-3-Clause')
depends=('kitty>=0.42.2' 'glibc' 'libgcc')
optdepends=('shader-slang: shader effects'
            'ddcutil: brightness of external monitors over DDC/CI'
            'upower: battery module'
            'power-profiles-daemon: powerprofiles module'
            'networkmanager: wifi module'
            'bluez: bluetooth module'
            'pipewire-pulse: volume module (or pulseaudio)'
            'xdg-desktop-portal: idleinhibitor module'
            'libnotify: startup warnings as notifications')
provides=("pawbar=$pkgver")
conflicts=('pawbar')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/pawbar-v$pkgver-linux-x86_64.tar.gz"{,.asc})
source_aarch64=("$url/releases/download/v$pkgver/pawbar-v$pkgver-linux-aarch64.tar.gz"{,.asc})
sha256sums_x86_64=('01b939a67caefa94ed8f5be05c377704b11bbe6f6e0c85fe7f8bcfeca3a7c8d4' 'SKIP')
sha256sums_aarch64=('28ba343d5dcd66b1c101a63691f3fbccf373c7fc84dbf60494a45e0b75b5ea30' 'SKIP')
validpgpkeys=('E67627614BDDA9C01076F211F558B2A2512E1295')

package() {
  cd "pawbar-v$pkgver-linux-$CARCH"
  install -Dm755 pawbar -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 pawbar.yaml -t "$pkgdir/usr/share/doc/$pkgname/examples/"
}
