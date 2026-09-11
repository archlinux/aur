# Maintainer: Sergius <sergius AT sarbs DOT xyz>

_gitname=dotfiles
pkgname=sarbs-dotfiles-git
pkgver=2026.09.06.r200.gd4c4b9d
pkgrel=1
pkgdesc="Sergi's Dotfiles als /etc/skel-Vorlage für neue Nutzer (Teil von SARBS)"
arch=('any')
url="https://codeberg.org/Sergius/dotfiles"
license=('MIT')
depends=()
makedepends=('git')
provides=('sarbs-dotfiles')
conflicts=('sarbs-dotfiles')
install="$pkgname.install"
source=("git+$url")
sha256sums=('SKIP')

pkgver() {
  cd "$_gitname"
  printf "%s.r%s.g%s" "$(git log -1 --format=%cd --date=format:'%Y.%m.%d')" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  # makepkg leert die Umgebung; ohne UTF-8-Locale warnt bsdtar
  # beim Packen der deutschen Dateinamen.
  export LC_ALL=C.utf8

  # Dotfiles als Skelett für neue Nutzer: „useradd -m“ kopiert den
  # Inhalt von /etc/skel automatisch ins neue Home-Verzeichnis.
  install -d "$pkgdir/etc/skel"
  cp -a "$_gitname/." "$pkgdir/etc/skel/"

  # Repo-Metadaten und Doku gehören nicht in ein Home-Verzeichnis
  rm -rf "$pkgdir/etc/skel/.git"
  rm -f "$pkgdir/etc/skel/"*.md \
    "$pkgdir/etc/skel/FUNDING.yml" \
    "$pkgdir/etc/skel/.gitmodules"

  install -Dm644 "$_gitname/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
