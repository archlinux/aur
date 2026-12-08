# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt tidings binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-tidings-bin
_app=tidings
pkgver=0.3.0
pkgrel=1
pkgdesc="Notifications for Wayland: popups, lasting history, do not disturb and per-app rules, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'fontconfig')
provides=('soroi-tidings' 'notification-daemon')
conflicts=('soroi-tidings')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('227d448e2a10220ddae25cdc077267ce3799f97f20dfd91a07647e44dd169a6b')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 tidings "$pkgdir/usr/bin/tidings"
  install -Dm644 tidings.desktop "$pkgdir/usr/share/applications/tidings.desktop"
  install -Dm644 tidings.shortcuts "$pkgdir/usr/share/beacon/shortcuts/tidings.shortcuts"
  install -Dm644 dev.soroi.Tidings.service "$pkgdir/usr/share/dbus-1/services/dev.soroi.Tidings.service"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/tidings-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/tidings.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/tidings.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/tidings-256.png "$pkgdir/usr/share/pixmaps/tidings.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
