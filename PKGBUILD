# Maintainer: ClaudeGontier
# AUR package bakaswipe-bin: binary from the GitHub release's Linux archive.
# Template: .github/workflows/aur.yml fills in pkgver + sha256 and pushes to the AUR on every release.
pkgname=bakaswipe-bin
_pkgname=bakaswipe
pkgver=2.0.3
pkgrel=1
pkgdesc="Fill your MyAnimeList list by swiping (native Wayland)"
arch=('x86_64')
url="https://github.com/ClaudeGontier/BakaSwipe-Rebirth"
license=('GPL-3.0-only')
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libxkbcommon' 'wayland')
optdepends=('xdg-utils: open the MyAnimeList sign-in page in the browser')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!debug' '!strip')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
sha256sums_x86_64=('1eb1278c015e17b45a6a7ce4e7a5b334eff83f4832bd0eebc2d96532c4b1fd56')

package() {
  cd "$_pkgname-$pkgver-$CARCH-linux"
  install -Dm755 bakaswipe "$pkgdir/usr/bin/bakaswipe"
  install -Dm644 bakaswipe.desktop "$pkgdir/usr/share/applications/bakaswipe.desktop"
  install -Dm644 bakaswipe.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/bakaswipe.png"
}
