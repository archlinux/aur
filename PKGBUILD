# Maintainer: Sergius <sergius AT sarbs DOT xyz>

_gitname=dotfiles
pkgname=sarbs-dotfiles-git
pkgver=2026.09.06.r200.gd4c4b9d
pkgrel=1
pkgdesc="Sergi's Dotfiles als (Teil von SARBS)"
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
  export LC_ALL=C.UTF8

  # Dotfiles als Skelett für neue Nutzer: „useradd -m“ kopiert den
  # Inhalt von /etc/skel automatisch ins neue Home-Verzeichnis.
  install -d "$pkgdir/etc/skel"
  cp -a "$_gitname/." "$pkgdir/etc/skel/"

  # Verzeichnisse erstellen
  mkdir -p "$pkgdir/etc/skel/Bilder/screenshots/"
  mkdir -p "$pkgdir/etc/skel/Bilder/mpv/"
  mkdir -p "$pkgdir/etc/skel/Bücher"
  mkdir -p "$pkgdir/etc/skel/Dokumente"
  mkdir -p "$pkgdir/etc/skel/Downloads"
  mkdir -p "$pkgdir/etc/skel/Filme"
  mkdir -p "$pkgdir/etc/skel/Games"
  mkdir -p "$pkgdir/etc/skel/Magazine"
  mkdir -p "$pkgdir/etc/skel/Musik"
  mkdir -p "$pkgdir/etc/skel/Podcast/aufnahmen/"
  mkdir -p "$pkgdir/etc/skel/Serien/"
  mkdir -p "$pkgdir/etc/skel/Videos/scr/"
  mkdir -p "$pkgdir/etc/skel/.local/state/zsh/"
  mkdir -p "$pkgdir/etc/skel/.cache/zsh/"
  mkdir -p "$pkgdir/etc/skel/.config/abook/"
  mkdir -p "$pkgdir/etc/skel/.config/mpd/playlists/"
  mkdir -p "$pkgdir/etc/skel/.abook/"

  # Repo-Metadaten und Doku gehören nicht in ein Home-Verzeichnis
  rm -rf "$pkgdir/etc/skel/.git"
  rm -f "$pkgdir/etc/skel/*.md"
  rm -f "$pkgdir/etc/skel/FUNDING.yml"
  rm -f "$pkgdir/etc/skel/.gitmodules"

  install -Dm644 "$_gitname/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
