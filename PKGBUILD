# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt swarm binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-swarm-bin
_app=swarm
pkgver=0.3.0
pkgrel=1
pkgdesc="A torrent client: magnet links, search, and streaming into the video player while it downloads, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('soroi-matinee: plays streams while they download' 'xdg-utils: open folders and the default player')
provides=('soroi-swarm')
conflicts=('soroi-swarm')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('6c8e5fdc1da42aa272fbefb1ae44ef96997b5926716942668cf93bb7612ed475')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 swarm "$pkgdir/usr/bin/swarm"
  install -Dm644 swarm.desktop "$pkgdir/usr/share/applications/swarm.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/swarm-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/swarm.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/swarm.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/swarm-256.png "$pkgdir/usr/share/pixmaps/swarm.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
