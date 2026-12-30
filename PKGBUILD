# Maintainer: Harsh Sharma <harsh@codelif.in>

pkgname=pawbar-bin
pkgver=0.3.1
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
            'xdg-desktop-portal: awake module'
            'libnotify: startup warnings as notifications')
provides=("pawbar=$pkgver")
conflicts=('pawbar')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/pawbar-v$pkgver-linux-x86_64.tar.gz"{,.asc})
source_aarch64=("$url/releases/download/v$pkgver/pawbar-v$pkgver-linux-aarch64.tar.gz"{,.asc})
# scripts/release.sh fills these in on the aur
sha256sums_x86_64=('81d3bdbbb02e6dd4305e4d4a57b89a19ba588aeab1aca71feb43355059540e87' 'SKIP')
sha256sums_aarch64=('da632760677d8e83a5e5adf4c3b04c2223ac66a3a5248056407e81c6b8ef560b' 'SKIP')
validpgpkeys=('E67627614BDDA9C01076F211F558B2A2512E1295')

package() {
  cd "pawbar-v$pkgver-linux-$CARCH"
  install -Dm755 pawbar -t "$pkgdir/usr/bin/"
  install -Dm644 pawbar.1 -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 LICENSE THIRD-PARTY-LICENSES -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  cp -r --no-preserve=ownership examples "$pkgdir/usr/share/doc/$pkgname/"
}
