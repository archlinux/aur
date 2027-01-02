# Maintainer: carlinhoshk <carlosmdohk@gmail.com>

pkgname=stremio-lazy-git
pkgver=1.0.0.r0.gb8df340
pkgrel=1
pkgdesc="On-demand Stremio Web launcher with an idle auto-close watchdog (git)"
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
makedepends=('git')
provides=('stremio-lazy')
conflicts=('stremio-lazy')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf '1.0.0.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

package() {
  cd "$srcdir/$pkgname"
  install -Dm755 stremio-lazy "$pkgdir/usr/bin/stremio-lazy"
  install -Dm644 stremio-lazy.desktop "$pkgdir/usr/share/applications/stremio-lazy.desktop"
  install -Dm644 stremio-web.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/stremio-web.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
