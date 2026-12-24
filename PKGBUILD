# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt bough binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-bough-bin
_app=bough
pkgver=0.3.1
pkgrel=1
pkgdesc="A git graph: branches, commits with their diffs, staging and the everyday git actions, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'git' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('zenity: pick a folder with a dialog')
provides=('soroi-bough')
conflicts=('soroi-bough')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('a1f2803656acda056f346a23e9b22f4e0af8d9f5083c00404bdd8dd53414a222')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 bough "$pkgdir/usr/bin/bough"
  install -Dm644 bough.desktop "$pkgdir/usr/share/applications/bough.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/bough-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/bough.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/bough.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/bough-256.png "$pkgdir/usr/share/pixmaps/bough.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
