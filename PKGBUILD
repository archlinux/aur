# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt rove binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-rove-bin
_app=rove
pkgver=0.6.1
pkgrel=1
pkgdesc="Chromium browser that blocks ads and cookie banners, and that AI apps can use over MCP (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('cef>=158' 'gcc-libs' 'glibc' 'hicolor-icon-theme')
provides=('soroi-rove')
conflicts=('soroi-rove')
options=('!debug' '!strip')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4a73e6e04987b077545f4f149804352768f939c5206559454f3cfb7bdf81399d')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 rove "$pkgdir/usr/bin/rove"
  install -Dm644 rove.desktop "$pkgdir/usr/share/applications/rove.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/rove-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/rove.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rove.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/rove-256.png "$pkgdir/usr/share/pixmaps/rove.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
