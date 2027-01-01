# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt twofold binaries from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-twofold-bin
_app=twofold
pkgver=0.5.0
pkgrel=1
pkgdesc="Before and after side by side, for reviewing what an AI agent changed in pages, pictures and games (prebuilt binaries)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
# Rove has the Chromium library that shows the web pages.
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'libglvnd' 'libxkbcommon' 'mesa' 'soroi-rove' 'wayland')
provides=('soroi-twofold')
conflicts=('soroi-twofold')
options=('!debug' '!strip')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('7eb6fa3cc5149f5a41fcf90ffce602af18ee47e74f0e63aafa3effafff5fc8fe')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 twofold "$pkgdir/usr/bin/twofold"
  install -Dm755 twofold-web "$pkgdir/usr/bin/twofold-web"
  install -Dm644 twofold.desktop "$pkgdir/usr/share/applications/twofold.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/twofold-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/twofold.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/twofold.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/twofold-256.png "$pkgdir/usr/share/pixmaps/twofold.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
