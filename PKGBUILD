# Maintainer: Shadow Wizard Money Gang <test@example.org>

pkgname='noto-emoji-icons'
pkgdesc='Noto Emoji PNG icons (emoji-*) installed as hicolor icon-theme drop-in'
pkgver='20260924'
pkgrel='1'
arch=('any')
url='https://github.com/googlefonts/noto-emoji'
license=('MIT')
depends=('hicolor-icon-theme')
makedepends=('python-fonttools' 'noto-fonts-emoji')
source=('extract.py')
sha256sums=('SKIP')

# Keep pkgver in sync with the installed noto-fonts-emoji version.
pkgver() {
  local v
  v=$(pacman -Q noto-fonts-emoji 2>/dev/null | awk '{print $2}') || true
  v=${v#*:}   # strip epoch
  v=${v%%-*}  # strip pkgrel
  v=${v//[!0-9.]/}
  printf '%s\n' "${v:-$pkgver}"
}

build() {
  cd "$srcdir"
  local font="/usr/share/fonts/noto/NotoColorEmoji.ttf"
  if [[ ! -f "$font" ]]; then
    echo "error: $font not found (install noto-fonts-emoji)" >&2
    return 1
  fi
  python3 "$srcdir/extract.py" "$font" "$srcdir/emotes"
}

package() {
  # Drop-in into hicolor so emoji-* icons are available in every icon theme (no theme switching).
  local dest="$pkgdir/usr/share/icons/hicolor/scalable/emotes"
  install -dm755 "$dest"
  find "$srcdir/emotes" -type f -name 'emoji-*.png' -exec install -Dm644 -t "$dest" {} +

  # License (from system package; matches the font we extracted from)
  if [[ -f /usr/share/licenses/noto-fonts-emoji/LICENSE ]]; then
    install -Dm644 /usr/share/licenses/noto-fonts-emoji/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
