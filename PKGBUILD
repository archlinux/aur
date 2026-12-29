# Maintainer: gaou-piou <i dot am dot piou at gmail dot com>
# Contributor: Mark Wagie <mark dot wagie at tutanota dot com>
pkgname=fluent-gtk-theme-fixed-git
_name=fluent-gtk-theme
_fixes=fluent
pkgver=2025.04.17.r44.g7a49a46.f30.6d99e4f
pkgrel=1
pkgdesc="Fluent design GTK theme, with GTK 3/4 geometry fixes (window buttons, headerbars, Nautilus, Electron/Chromium titlebars)"
arch=('any')
url='https://github.com/vinceliuice/Fluent-gtk-theme'
license=('GPL-3.0-or-later')
depends=('gnome-themes-extra' 'gtk3')
makedepends=('git' 'gnome-shell' 'sassc' 'setconf')
optdepends=('gtk-engine-murrine: GTK 2 support'
            'fluent-icon-theme: Matching icon theme'
            'fluent-cursor-theme: Matching cursor theme')
provides=("${_name}")
conflicts=("${_name}" "${_name}-git")
options=('!strip' '!debug')
install=fluent-gtk-theme-fixed.install
source=("${_name}::git+https://github.com/vinceliuice/Fluent-gtk-theme.git"
        "wallpaper::git+https://github.com/vinceliuice/Fluent-gtk-theme.git#branch=Wallpaper")
sha256sums=('SKIP'
            'SKIP')
# The fixes follow the main branch of github.com/gaou-piou/gtk-theme-fixes, so a change there needs
# no package update; pkgver() records which commit a build took. local_build=true: they come from a
# gtk-theme-fixes/ working tree in a parent directory of this PKGBUILD instead (uncommitted changes
# included).
if [[ ${local_build:-} != true ]]; then
  source+=('gtk-theme-fixes::git+https://github.com/gaou-piou/gtk-theme-fixes.git')
  sha256sums+=('SKIP')
fi

_local_fixes() {
  local d=$startdir
  until [[ -d $d/gtk-theme-fixes/generic || $d == / ]]; do d=$(dirname "$d"); done
  if [[ ! -d $d/gtk-theme-fixes/generic ]]; then
    error "local_build: no gtk-theme-fixes/ in a parent directory of $startdir"
    return 1
  fi
  printf '%s\n' "$d/gtk-theme-fixes"
}

# <theme version>.f<count>.<commit>: the commits of gtk-theme-fixes that change the files this
# package uses (generic/ and its own directory), so other themes' fixes leave the version alone
pkgver() {
  local theme="$srcdir/${_name}" fixes="$srcdir/gtk-theme-fixes" v
  if [[ ${local_build:-} == true ]]; then
    fixes=$(_local_fixes) || return 1
  fi
  if v=$(git -C "$theme" describe --long --tags --abbrev=7 2>/dev/null); then
    v=$(sed 's/\([^-]*-g\)/r\1/;s/-/./g' <<< "$v")
  else
    v=r$(git -C "$theme" rev-list --count HEAD).g$(git -C "$theme" rev-parse --short=7 HEAD)
  fi
  printf '%s.f%s.%s' "$v" "$(git -C "$fixes" rev-list --count HEAD -- generic "${_fixes}")" \
    "$(git -C "$fixes" log -1 --format=%h --abbrev=7 HEAD -- generic "${_fixes}")"
}

prepare() {
  local fx="$srcdir/gtk-theme-fixes"
  if [[ ${local_build:-} == true ]]; then
    local d
    d=$(_local_fixes) || return 1
    warning "local_build: fixes from $d (uncommitted changes included)"
    rm -rf "$fx" && mkdir "$fx"
    cp -r "$d/generic" "$d/${_fixes}" "$fx/"
  fi
  cd "${_name}"

  local sass=src/_sass
  cp "$fx/generic/fixes-3.0.scss" "$sass/_fixes-3.0.scss"
  cp "$fx/generic/fixes-4.0.scss" "$sass/_fixes-4.0.scss"
  cp "$fx/${_fixes}/fixes-variables.scss" "$sass/_fixes-variables.scss"
  cp "$fx/${_fixes}/local-fixes-3.0.scss" "$sass/_local-fixes-3.0.scss"
  cp "$fx/${_fixes}/local-fixes-4.0.scss" "$sass/_local-fixes-4.0.scss"

  # the fixes are imported near the end of each GTK entry file, after the theme's own partials,
  # so they see its variables
  local f
  for f in src/gtk/3.0/*.scss; do
    sed -i "$(awk 'END { print NR - 5 }' "$f") a @import '../../_sass/fixes-variables';" "$f"
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../_sass/fixes-3.0';" "$f"
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../_sass/local-fixes-3.0';" "$f"
  done
  for f in src/gtk/4.0/*.scss; do
    sed -i "$(awk 'END { print NR - 6 }' "$f") a @import '../../_sass/fixes-variables';" "$f"
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../_sass/fixes-4.0';" "$f"
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../_sass/local-fixes-4.0';" "$f"
  done

  cd "$srcdir/wallpaper"
  setconf install-gnome-backgrounds.sh BACKGROUND_DIR "$pkgdir/usr/share/backgrounds"
  setconf install-gnome-backgrounds.sh PROPERTIES_DIR "$pkgdir/usr/share/gnome-background-properties"
  setconf install-wallpapers.sh WALLPAPER_DIR "$pkgdir/usr/share/backgrounds"
}

# Build-time questions. Each has a variable that answers it without asking (theme_accents,
# theme_colors, theme_tweaks, mac_buttons, ...); otherwise makepkg asks on the terminal, and takes
# the default shown on Enter or when there is no terminal (chroot, CI, detached AUR helpers).
# _pick PRESET QUESTION DEFAULT CHOICE... prints the chosen choices, one per line.
_pick() {
  local answer=$1 question=$2 default=$3 menu='' word i
  shift 3
  local -a choices=("$@") words=() chosen=()
  if [[ -z $answer ]] && { : </dev/tty; } 2>/dev/null; then
    for i in "${!choices[@]}"; do menu+=" $((i + 1))) ${choices[i]}"; done
    printf '%s:%s\n' "$question" "$menu" >/dev/tty
    read -r -p "  numbers or names, 'all' or 'none' [$default] " answer </dev/tty 2>/dev/tty || true
  fi
  read -r -a words <<< "${answer//,/ }"
  ((${#words[@]})) || read -r -a words <<< "$default"
  for word in "${words[@]}"; do
    word=${word,,}
    if [[ $word == all ]]; then
      chosen+=("${choices[@]}")
    elif [[ $word == none ]]; then
      continue
    elif [[ $word =~ ^[1-9][0-9]?$ ]] && ((word <= ${#choices[@]})); then
      chosen+=("${choices[word - 1]}")
    elif [[ " ${choices[*]} " == *" $word "* ]]; then
      chosen+=("$word")
    else
      error "$question: unknown answer '$word' (one of: ${choices[*]}, all, none)"
      return 1
    fi
  done
  ((${#chosen[@]} == 0)) || printf '%s\n' "${chosen[@]}" | awk '!seen[$0]++'
}

# succeeds for macOS-style window buttons
_ask_mac_buttons() {
  local answer=
  if [[ -z ${mac_buttons:-} ]] && { : </dev/tty; } 2>/dev/null; then
    read -r -p "Fluent window buttons: [n]ormal or [m]ac? [N/m] " answer </dev/tty >/dev/tty 2>&1 || true
    [[ ${answer,,} == m* ]] && mac_buttons=true
  fi
  [[ ${mac_buttons:-} == true ]]
}

# standard size. Fluent has no color schemes; "square" is its square window buttons.
# Mac window buttons are not one of its options: $mac_buttons in its _tweaks.scss (which install.sh
# copies for every variant) switches the fixes, so the theme names do not change. They replace the
# window buttons, so "square" is dropped with them.
package() {
  cd "${_name}"
  local list accents tweaks
  list=$(_pick "${theme_accents:-}" 'Fluent accents' 'all' \
    default purple pink red orange yellow green teal grey) || return 1
  mapfile -t accents <<< "$list"
  [[ -n $list ]] || { error 'Fluent: choose at least one of the accents'; return 1; }
  list=$(_pick "${theme_tweaks:-}" 'Fluent tweaks' 'solid round float noborder' \
    solid round float noborder blur square) || return 1
  mapfile -t tweaks <<< "$list"
  [[ -n $list ]] || tweaks=()
  # package() may run again on the same sources (makepkg -R): the line goes, then comes back if asked
  sed -i '/^\$mac_buttons:/d' src/_sass/_tweaks.scss
  if _ask_mac_buttons; then
    printf '%s\n' "\$mac_buttons: 'true';" >> src/_sass/_tweaks.scss
    if [[ " ${tweaks[*]} " == *" square "* ]]; then
      warning 'Fluent: square window buttons are left out, the mac buttons replace them'
      local t kept=()
      for t in "${tweaks[@]}"; do [[ $t == square ]] || kept+=("$t"); done
      tweaks=(${kept[@]+"${kept[@]}"})
    fi
  fi
  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
  install -d "${pkgdir}/usr/share/themes"
  # TERM: install.sh draws a spinner with tput, which fails without one (clean chroots)
  TERM=${TERM:-dumb} ./install.sh -t "${accents[@]}" -i default -s standard \
    ${tweaks[0]+--tweaks "${tweaks[@]}"} -d "${pkgdir}/usr/share/themes"
  rm -rf "${pkgdir}"/usr/share/themes/{Fluent,Fluent-*}/gnome-shell/extensions

  install -d "${pkgdir}/usr/share/doc/${_name}"
  cp -r src/firefox "${pkgdir}/usr/share/doc/${_name}"

  cd "$srcdir/wallpaper"
  install -d "${pkgdir}"/usr/share/{backgrounds,gnome-background-properties}
  ./install-gnome-backgrounds.sh
  ./install-wallpapers.sh
}
