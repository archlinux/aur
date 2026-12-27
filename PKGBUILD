# Maintainer: gaou-piou <i dot am dot piou at gmail dot com>
# Contributor: Mark Wagie <mark dot wagie at proton dot me>
pkgname=colloid-gtk-theme-fixed-git
_name=colloid-gtk-theme
_fixes=colloid
pkgver=2026.08.08.r3.gfe11342.f42.934e5b2
pkgrel=2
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
    read -r -p "Colloid window buttons: [n]ormal or [m]ac? [N/m] " answer </dev/tty >/dev/tty 2>&1 || true
    [[ ${answer,,} == m* ]] && mac_buttons=true
  fi
  [[ ${mac_buttons:-} == true ]]
}

# the names a color's own package goes by. Outside package(): makepkg --printsrcinfo reads the
# provides/conflicts lines there without running them, and would list an empty color
_claim_scheme() {
  provides+=("colloid-$1-gtk-theme")
  conflicts+=("colloid-$1-gtk-theme" "colloid-$1-gtk-theme-git")
}

# Color schemes are themes of their own (Colloid-Dark, Colloid-Dark-Nord, ...), so one package holds
# whichever are chosen (colloid_colors still answers that question). Window buttons: Colloid's
# "normal" glyphs or its macOS circles; the fixes take both from the theme's $window_button, so the
# theme names do not change.
package() {
  cd "${_name}"
  local list scheme buttons=() colors accents tweaks
  list=$(_pick "${theme_colors:-${colloid_colors:-}}" 'Colloid colors' 'default' \
    default catppuccin dracula everforest gruvbox nord) || return 1
  mapfile -t colors <<< "$list"
  [[ -n $list ]] || { error 'Colloid: choose at least one of the colors'; return 1; }
  list=$(_pick "${theme_accents:-}" 'Colloid accents' 'all' \
    default purple pink red orange yellow green teal grey) || return 1
  mapfile -t accents <<< "$list"
  [[ -n $list ]] || { error 'Colloid: choose at least one of the accents'; return 1; }
  list=$(_pick "${theme_tweaks:-}" 'Colloid tweaks' 'float rimless' \
    float rimless black) || return 1
  mapfile -t tweaks <<< "$list"
  [[ -n $list ]] || tweaks=()
  _ask_mac_buttons || buttons=(normal)

  provides=('colloid-gtk-theme')
  conflicts=('colloid-gtk-theme' 'colloid-gtk-theme-git')
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/share/themes"
  local args
  for scheme in "${colors[@]}"; do
    args=("${tweaks[@]}" "${buttons[@]}")
    if [[ $scheme != default ]]; then
      args+=("$scheme")
      _claim_scheme "$scheme"
    fi
    # TERM: install.sh draws a spinner with tput, which fails without one (clean chroots)
    TERM=${TERM:-dumb} ./install.sh -t "${accents[@]}" ${args[0]+--tweaks "${args[@]}"} \
      -d "${pkgdir}/usr/share/themes"
  done
}
