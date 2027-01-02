# Maintainer: ferric contributors
pkgname=ferric
pkgver=0.2.0
pkgrel=2
pkgdesc="RDP connection manager for Hyprland/Niri/KDE Wayland (xfreerdp3), in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/auditor3d/ferric"
license=('MIT')
depends=('freerdp' 'libnotify')
optdepends=(
  'quickshell: selector and view-only shield UI'
  'walker: fallback profile picker'
  'wofi: fallback profile picker'
  'rofi: fallback profile picker'
  'hyprland: Hyprland window management'
  'niri: Niri window management'
  'wireguard-tools: VPN check'
)
makedepends=('cargo')
conflicts=('rdp-connect')
provides=('rdp-connect')
source=("$pkgname-$pkgver.tar.gz::https://github.com/auditor3d/ferric/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('fa71129af50936812ceca91916947289b6587852d9465f112e119e1372daaa3f')

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --locked --offline
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 ui/shell.qml ui/shield.qml -t "$pkgdir/usr/share/$pkgname/ui/"
  install -Dm644 assets/$pkgname.desktop "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -Dm644 assets/$pkgname.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
