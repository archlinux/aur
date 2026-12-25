# Maintainer: Harsh Sharma <harsh@codelif.in>

pkgname=pawbar-bin
pkgver=0.2.1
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
sha256sums_x86_64=('ec2826a3dedbdd58892ee916ed76e7ccf1f335ea794c30e44522ef6da2a5e228' 'SKIP')
sha256sums_aarch64=('764fe77462c01610335c072f79b6b857617149c9a3ec8061bffa727f6a550e5d' 'SKIP')
validpgpkeys=('E67627614BDDA9C01076F211F558B2A2512E1295')

package() {
  cd "pawbar-v$pkgver-linux-$CARCH"
  install -Dm755 pawbar -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 pawbar.yaml -t "$pkgdir/usr/share/doc/$pkgname/examples/"
}
