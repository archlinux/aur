# Maintainer: CPT Dawn <ping@cptdawn.dev>
pkgname=nexus-nm-bin
pkgver=2.0.2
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
sha256sums_x86_64=('24e4a4f43b289b178842f839bba0687e1d45bb2cff7338888737b1b0a0899c9f')
sha256sums_aarch64=('c52e59f0cca42ac7faec34d0db32fc762b9810d2bb6970c429a05e7de33c61f6')

package() {
  cd "nexus-$pkgver-$CARCH-linux"
  cp -a usr "$pkgdir/usr"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/nexus/README.md"
  install -Dm644 POLKIT.md "$pkgdir/usr/share/doc/nexus/POLKIT.md"
}
