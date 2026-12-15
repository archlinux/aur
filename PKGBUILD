# Maintainer: Harsh Sharma <harsh@codelif.in>

pkgname=pawbar-bin
pkgver=0.1.2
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
sha256sums_x86_64=('7feb36e15616285fc5496c3eb9192f2a6cd98e9fc80bfe3a0b3d1b7772e18f9f' 'SKIP')
sha256sums_aarch64=('fc79c58166171a400cf11d19cb6383c7d8e9568a62011dcd9de87f79537a3d7b' 'SKIP')
validpgpkeys=('E67627614BDDA9C01076F211F558B2A2512E1295')

package() {
  cd "pawbar-v$pkgver-linux-$CARCH"
  install -Dm755 pawbar -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 pawbar.yaml -t "$pkgdir/usr/share/doc/$pkgname/examples/"
}
