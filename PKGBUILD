# Maintainer: Jeremy MountainJohnson <jay@jskier.com>

pkgname=agata-gtk-theme
pkgver=1.1.3
pkgrel=1
pkgdesc="Agata GTK 2/3/4, GNOME Shell 51, Cinnamon and Xfwm4 theme in Nord and Gruvbox, dark and light"
arch=('any')
url="https://github.com/deividsonorio/agata-gtk-theme"
license=('GPL-3.0-only')
optdepends=(
  'gtk-engine-murrine: GTK 2 applications'
  'gnome-shell: GNOME Shell theme'
  'gnome-shell-extensions: User Themes extension to apply the Shell theme'
  'cinnamon: Cinnamon desktop theme'
  'xfwm4: Xfce window borders'
)
options=('!strip')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ac0ef4e2ab8fd7733e0cccc4e5022bbea0fb68d462184afa0d5d70fe022854f3')

# Upstream's install.sh appends component CSS for the running GNOME Shell version.
# Do the same here for the version Arch ships.
_shellver=51

prepare() {
  cd "$pkgname-$pkgver"
  local theme css part
  for theme in themes/*; do
    css="$theme/gnome-shell/gnome-shell.css"
    for part in "patches/gnome-shell/$_shellver/${theme##*/}"/*.css; do
      printf '\n\n' >> "$css"
      cat "$part" >> "$css"
    done
  done
}

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr/share/themes" "$pkgdir/usr/share/backgrounds/agata"
  cp -r --no-preserve=mode,ownership themes/* "$pkgdir/usr/share/themes/"
  install -m644 wallpapers/*.jpg "$pkgdir/usr/share/backgrounds/agata/"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
