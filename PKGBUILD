# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt moorings binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-moorings-bin
_app=moorings
pkgver=0.4.1
pkgrel=1
pkgdesc="Every dev server that runs on this computer: project, port, page title and state, with Rosé Pine themes (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('docker: published ports of containers' 'xdg-utils: open pages and folders')
provides=('soroi-moorings')
conflicts=('soroi-moorings')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2595fdea013357f284b4148f7fad5a06d85eb12fc1a02dc89ed7f2307fe8449f')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 moorings "$pkgdir/usr/bin/moorings"
  install -Dm644 moorings.desktop "$pkgdir/usr/share/applications/moorings.desktop"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/moorings-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/moorings.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/moorings.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/moorings-256.png "$pkgdir/usr/share/pixmaps/moorings.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
