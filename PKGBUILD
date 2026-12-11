# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt uplink binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-uplink-bin
_app=uplink
pkgver=0.6.0
pkgrel=1
pkgdesc="A clean network manager: Wi-Fi, wired and VPN connections on one screen, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'networkmanager')
provides=('soroi-uplink')
conflicts=('soroi-uplink' 'uplink')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d7aafcb05f3ff26a15446e5d2f57ee1dc3e8aa02503e68dca0d2d299b4536c6b')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 uplink "$pkgdir/usr/bin/uplink"
  install -Dm644 uplink.desktop "$pkgdir/usr/share/applications/uplink.desktop"
  install -Dm644 uplink.shortcuts "$pkgdir/usr/share/beacon/shortcuts/uplink.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/uplink-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/uplink.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/uplink.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/uplink-256.png "$pkgdir/usr/share/pixmaps/uplink.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
