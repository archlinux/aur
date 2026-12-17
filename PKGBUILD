# Maintainer: CPT Dawn <ping@cptdawn.dev>
pkgname=nexus-nm-bin
pkgver=2.0.1
pkgrel=1
pkgdesc='Keyboard-first TUI and CLI for NetworkManager on Wayland: Wi-Fi, Ethernet, VPN, hotspot and tethering, never as root (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/CPT-Dawn/Nexus'
license=('MIT')
depends=('glibc' 'gcc-libs' 'networkmanager')
optdepends=('polkit: authorise Wi-Fi and Profile changes (see /usr/share/doc/nexus/POLKIT.md)'
            'iw: count the stations joined to a Hotspot'
            'xdg-utils: open a Portal login page in the browser (xdg-open)'
            'xdg-terminal-exec: open a terminal from notification actions (else $TERMINAL is used)')
provides=('nexus' "nexus-nm=$pkgver")
conflicts=('nexus' 'nexus-nm')
source_x86_64=("nexus-$pkgver-x86_64.tar.gz::https://github.com/CPT-Dawn/Nexus/releases/download/v$pkgver/nexus-$pkgver-x86_64-linux.tar.gz")
source_aarch64=("nexus-$pkgver-aarch64.tar.gz::https://github.com/CPT-Dawn/Nexus/releases/download/v$pkgver/nexus-$pkgver-aarch64-linux.tar.gz")
sha256sums_x86_64=('0d02bedf4fa3eedf8ae010e8182e482ec16640b1797ede372944b71ce02e0c6e')
sha256sums_aarch64=('1ff50d76c37fa7f58d104e4736e94ac12cdfe828173afbe347bbde5e21bd125f')

package() {
  cd "nexus-$pkgver-$CARCH-linux"
  cp -a usr "$pkgdir/usr"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/nexus/README.md"
  install -Dm644 POLKIT.md "$pkgdir/usr/share/doc/nexus/POLKIT.md"
}
