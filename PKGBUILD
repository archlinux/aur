# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt soroi-posts binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-posts-bin
_app=soroi-posts
pkgver=0.2.0
pkgrel=1
pkgdesc="Posts: answer threads from the accounts of your brands, and send each reply with Enter (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'soroi-rove')
optdepends=('xdg-utils: open the Soroi sign-in in the browser' 'libnotify: notices when something waits for you')
provides=('soroi-posts')
conflicts=('soroi-posts')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3b3401029b9862c4baad24f6f6a3e22c044af1583b07ecdc0acf4e8a42f61a1d')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 soroi-posts "$pkgdir/usr/bin/soroi-posts"
  install -Dm644 soroi-posts.desktop "$pkgdir/usr/share/applications/soroi-posts.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/soroi-posts-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/soroi-posts.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/soroi-posts.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/soroi-posts-256.png "$pkgdir/usr/share/pixmaps/soroi-posts.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
