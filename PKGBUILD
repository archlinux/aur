# Maintainer: Jeremy MountainJohnson <jay@jskier.com>

pkgname=agata-gtk-theme
pkgver=1.1.3
pkgrel=2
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

  # Upstream's compiled CSS has constructs GTK rejects: web-only "!important",
  # unexpanded Sass helpers and ID selectors that start with a digit.
  for css in themes/*/gtk-3.0/*.css themes/*/gtk-4.0/*.css; do
    sed -i -E \
      -e 's/ *!important//g' \
      -e 's/Opacity\(var\(([0-9.]+)\)\)/opacity(\1)/g' \
      -e 's/gtkmix\((#[0-9A-Fa-f]{6}), (#[0-9A-Fa-f]{6}), ([0-9])%\)/mix(\2, \1, 0.0\3)/g' \
      -e 's/gtkmix\((#[0-9A-Fa-f]{6}), (#[0-9A-Fa-f]{6}), ([0-9]{2})%\)/mix(\2, \1, 0.\3)/g' \
      -e 's/border-radius: 18px rgba\([^)]*\) 0 0;/border-radius: 18px 18px 0 0;/' \
      -e 's/#([0-9])([0-9A-Fa-f]{5})-color-button/#\\3\1 \2-color-button/g' \
      "$css"
  done

  # The light variants give the Budgie panel the dark variant's translucent
  # background under dark text, which is unreadable.
  for theme in themes/*-Light; do
    cat >> "$theme/gtk-3.0/gtk.css" <<'EOF'

/* Budgie panel on light variants */
.budgie-panel {
  background-color: @theme_bg_color;
}
.budgie-panel.transparent {
  background-color: alpha(@theme_bg_color, 0.85);
}
@define-color budgie_tasklist_indicator_color @theme_fg_color;
@define-color budgie_tasklist_indicator_color_active @theme_fg_color;
@define-color budgie_tasklist_indicator_color_active_window alpha(@theme_fg_color, 0.5);
EOF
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
