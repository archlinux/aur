# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt jukebox binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-jukebox-bin
_app=jukebox
pkgver=0.2.1
pkgrel=1
pkgdesc="A small player for Spotify: search, playlists, mixes that sort your songs, the queue and devices, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-utils: open the Spotify sign-in in the browser' 'procps-ng: stop the Spotify player that a crash left behind')
provides=('soroi-jukebox')
conflicts=('soroi-jukebox' 'jukebox')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('55eead24a4894da3eec6c138f883d0ba07933c2c2c2eba02f57f805c2176041d')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 jukebox "$pkgdir/usr/bin/jukebox"
  install -Dm644 jukebox.desktop "$pkgdir/usr/share/applications/jukebox.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/jukebox-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/jukebox.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/jukebox.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/jukebox-256.png "$pkgdir/usr/share/pixmaps/jukebox.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
