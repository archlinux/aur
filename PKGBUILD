# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt dayglass binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-dayglass-bin
_app=dayglass
pkgver=0.4.3
pkgrel=1
pkgdesc="A calendar popover for your bar, with Google Calendar and any iCal feed, in Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
provides=('soroi-dayglass')
conflicts=('soroi-dayglass')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('01ad24a6c7e64e49af631186d688027845589e8d078691fd5ba851d75e6001ad')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 dayglass "$pkgdir/usr/bin/dayglass"
  install -Dm644 dayglass.desktop "$pkgdir/usr/share/applications/dayglass.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/dayglass-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/dayglass.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dayglass.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/dayglass-256.png "$pkgdir/usr/share/pixmaps/dayglass.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
