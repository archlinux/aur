# Maintainer: CPT Dawn <ping@cptdawn.dev>
pkgname=nexus-nm-bin
pkgver=2.0.4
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
sha256sums_x86_64=('d659aff6adbd869848a304ece9f814c90d80ee387d409a166aa232ce5063d4a9')
sha256sums_aarch64=('dbdf9d230a9d8e55d8c211a05f8ec8c634630fc922081b61c66ec0664c163c44')

package() {
  cd "nexus-$pkgver-$CARCH-linux"
  cp -a usr "$pkgdir/usr"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/nexus/README.md"
  install -Dm644 POLKIT.md "$pkgdir/usr/share/doc/nexus/POLKIT.md"
}
