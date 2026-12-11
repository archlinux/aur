# Maintainer: Kaarel <github.com/kaareloun>
# Installs the prebuilt upkeep binary from the GitHub release. Updated by .github/workflows/release.yml.
pkgname=soroi-upkeep-bin
_app=upkeep
pkgver=0.10.0
pkgrel=1
pkgdesc="See what a pacman and AUR upgrade changes, and what needs your attention, before you run it (prebuilt binary)"
arch=('x86_64')
url="https://github.com/soroistack/soroi-desktop"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libxkbcommon' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'pacman' 'pacman-contrib' 'curl')
optdepends=('yay: upgrade AUR packages too' 'paru: upgrade AUR packages too')
provides=('soroi-upkeep')
conflicts=('soroi-upkeep' 'upkeep')
options=('!debug')
source_x86_64=("$_app-$pkgver-x86_64.tar.gz::$url/releases/download/$_app-v$pkgver/$_app-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('54d34b7a7f48e034866650a5c7564f620ba8b4f00856f213a42bab4b00f7b4f1')

package() {
  cd "$_app-v$pkgver-x86_64-unknown-linux-gnu"
  install -Dm755 upkeep "$pkgdir/usr/bin/upkeep"
  install -Dm644 upkeep.desktop "$pkgdir/usr/share/applications/upkeep.desktop"
  install -Dm644 upkeep.shortcuts "$pkgdir/usr/share/beacon/shortcuts/upkeep.shortcuts"
  for s in 32 48 64 128 256 512; do
    install -Dm644 "icons/upkeep-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/upkeep.png"
  done
  install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/upkeep.svg"
  # Some launchers look in pixmaps only.
  install -Dm644 icons/upkeep-256.png "$pkgdir/usr/share/pixmaps/upkeep.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
