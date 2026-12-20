# Maintainer: ClaudeGontier
# Paquet AUR bakaswipe-bin : binaire de l'archive Linux de la release GitHub.
# Modèle : .github/workflows/aur.yml remplit pkgver + sha256 et pousse sur l'AUR à chaque release.
pkgname=bakaswipe-bin
_pkgname=bakaswipe
pkgver=2.0.0
pkgrel=1
pkgdesc="Remplis ta liste MyAnimeList en swipant (Wayland natif)"
arch=('x86_64')
url="https://github.com/ClaudeGontier/BakaSwipe-Rebirth"
license=('GPL-3.0-only')
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libxkbcommon' 'wayland')
optdepends=('xdg-utils: ouvrir la page de connexion MyAnimeList dans le navigateur')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!debug' '!strip')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
sha256sums_x86_64=('98fe2c5d1ca84aa474860ccdb49ab30558bc5019fe307fc165e4ffecc4958ba1')

package() {
  cd "$_pkgname-$pkgver-$CARCH-linux"
  install -Dm755 bakaswipe "$pkgdir/usr/bin/bakaswipe"
  install -Dm644 bakaswipe.desktop "$pkgdir/usr/share/applications/bakaswipe.desktop"
  install -Dm644 bakaswipe.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/bakaswipe.png"
}
