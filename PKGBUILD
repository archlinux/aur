# Maintainer: carlinhoshk <carlosmdohk@gmail.com>

pkgname=stremio-lazy
pkgver=1.0.0
pkgrel=1
pkgdesc="On-demand Stremio Web launcher with an idle auto-close watchdog"
arch=('any')
url="https://github.com/carlinhoshk/stremio-lazy"
license=('MIT')
depends=('stremio-web' 'stremio-service-bin')
optdepends=(
  'jq: detect the active Stremio tab and focus through hyprctl'
  'wtype: reload an existing Stremio tab when the backend was restarted'
  'libnotify: desktop notification when the idle shutdown happens'
  'hyprland: window focus and title detection through hyprctl'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d452326abf13d2aae2f824190c9992316a8cea007ff14b8ec3f5d06ca5e6291c')

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 stremio-lazy "$pkgdir/usr/bin/stremio-lazy"
  install -Dm644 stremio-lazy.desktop "$pkgdir/usr/share/applications/stremio-lazy.desktop"
  install -Dm644 stremio-web.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/stremio-web.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
