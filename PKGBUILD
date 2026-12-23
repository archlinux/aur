# Maintainer: gaou-piou <i dot am dot piou at gmail dot com>
# Contributor: Mark Wagie <mark dot wagie at proton dot me>
pkgname=colloid-gtk-theme-fixed-git
_name=colloid-gtk-theme
_fixes=colloid
pkgver=2026.08.08.r3.gfe11342.f42.934e5b2
pkgrel=1
pkgdesc="Colloid GTK theme, with GTK 3/4 geometry fixes (window buttons, headerbars, Nautilus, Electron/Chromium titlebars)"
arch=('any')
url='https://github.com/vinceliuice/Colloid-gtk-theme'
license=('GPL-3.0-or-later')
depends=('gnome-themes-extra')
makedepends=('git' 'sassc')
optdepends=('colloid-cursors: Matching cursor theme'
            'colloid-icon-theme: Matching icon theme'
            'gtk-engine-murrine: GTK 2 support')
options=('!strip' '!debug')
install=colloid-gtk-theme-fixed.install
source=("${_name}::git+https://github.com/vinceliuice/Colloid-gtk-theme.git")
sha256sums=('SKIP')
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

  # install the variants side by side: each package's install.sh run cleans the themes first
  sed -i 's/clean_theme && install_theme/install_theme/g' install.sh

  local sass=src/sass
  cp "$fx/generic/fixes-3.0.scss" "$sass/_fixes-3.0.scss"
  cp "$fx/generic/fixes-4.0.scss" "$sass/_fixes-4.0.scss"
  cp "$fx/${_fixes}/local-fixes-3.0.scss" "$sass/_local-fixes-3.0.scss"
  cp "$fx/${_fixes}/local-fixes-4.0.scss" "$sass/_local-fixes-4.0.scss"
  cp "$fx/${_fixes}/fixes-variables.scss" "$sass/_fixes-variables.scss"

  # the fixes are imported near the end of each GTK entry file, after the theme's own partials,
  # so they see its variables
  local f
  for f in src/main/gtk-3.0/*.scss; do
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../sass/fixes-3.0';" "$f"
    sed -i "$(awk 'END { print NR - 6 }' "$f") a @import '../../sass/fixes-variables';" "$f"
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../sass/local-fixes-3.0';" "$f"
  done
  for f in src/main/gtk-4.0/*.scss; do
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../sass/fixes-4.0';" "$f"
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../sass/local-fixes-4.0';" "$f"
    sed -i "$(awk 'END { print NR - 6 }' "$f") a @import '../../sass/fixes-variables';" "$f"
  done
}

# Color schemes: each is a set of themes of its own (Colloid-Dark, Colloid-Dark-Nord, ...), so one
# package holds whichever are chosen. colloid_colors="default nord" (or "all") makepkg decides
# without asking; otherwise makepkg asks on the terminal, and builds the default colors alone on
# Enter or when there is no terminal.
_schemes=(default catppuccin dracula everforest gruvbox nord)

# prints the chosen schemes, one per line, from names or the numbers of the prompt
_choose_schemes() {
  local answer=${colloid_colors:-} word i menu=
  if [[ -z $answer ]] && { : </dev/tty; } 2>/dev/null; then
    for i in "${!_schemes[@]}"; do menu+=" $((i + 1))) ${_schemes[i]}"; done
    printf 'Colloid colors:%s\n' "$menu" >/dev/tty
    read -r -p "Which to build? numbers or names, or 'all' [1] " answer </dev/tty 2>/dev/tty || true
  fi
  local -a words chosen=()
  read -r -a words <<< "${answer//,/ }"
  for word in "${words[@]:-default}"; do
    word=${word,,}
    if [[ $word == all ]]; then
      chosen+=("${_schemes[@]}")
    elif [[ $word =~ ^[1-9]$ ]] && ((word <= ${#_schemes[@]})); then
      chosen+=("${_schemes[word - 1]}")
    elif [[ " ${_schemes[*]} " == *" $word "* ]]; then
      chosen+=("$word")
    else
      error "unknown Colloid color '$word' (one of: ${_schemes[*]}, all)"
      return 1
    fi
  done
  printf '%s\n' "${chosen[@]}" | awk '!seen[$0]++'
}

# the names a color's own package goes by. Outside package(): makepkg --printsrcinfo reads the
# provides/conflicts lines there without running them, and would list an empty color
_claim_scheme() {
  provides+=("colloid-$1-gtk-theme")
  conflicts+=("colloid-$1-gtk-theme" "colloid-$1-gtk-theme-git")
}

# floating panels, no window border.
# Window buttons: macOS-style (red/yellow/green circles, a darker dot on hover) or Colloid's "normal"
# glyph buttons; the fixes take both from the theme's $window_button, so the same package serves
# either and the theme names do not change. mac_buttons=true|false makepkg decides without asking;
# otherwise makepkg asks on the terminal (default: normal), and builds normal when there is no
# terminal (chroot, CI, AUR helpers that detach it).
package() {
  cd "${_name}"
  local list scheme answer=
  list=$(_choose_schemes) || return 1
  if [[ -z ${mac_buttons:-} ]] && { : </dev/tty; } 2>/dev/null; then
    read -r -p "Colloid window buttons: [n]ormal or [m]ac? [N/m] " answer </dev/tty >/dev/tty 2>&1 || true
    [[ ${answer,,} == m* ]] && mac_buttons=true
  fi
  local buttons=()
  [[ ${mac_buttons:-} == true ]] || buttons=(normal)

  provides=('colloid-gtk-theme')
  conflicts=('colloid-gtk-theme' 'colloid-gtk-theme-git')
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/share/themes"
  local tweaks
  for scheme in $list; do
    tweaks=()
    if [[ $scheme != default ]]; then
      tweaks=("$scheme")
      _claim_scheme "$scheme"
    fi
    # TERM: install.sh draws a spinner with tput, which fails without one (clean chroots)
    TERM=${TERM:-dumb} ./install.sh -t all --tweaks "${tweaks[@]}" "${buttons[@]}" float rimless \
      -d "${pkgdir}/usr/share/themes"
  done
}
