# Maintainer: gaou-piou <i dot am dot piou at gmail dot com>
# Contributor: Zane Fernandes <zane dot ferns360 at gmail dot com>
pkgname=relic-catppuccin-gtk-theme
_display='Catppuccin'
_repo=Catppuccin-GTK-Theme
_commit=a0f69cc33299dc97267c3507fe8a001aecc46b0f
_date=2026.06.25
pkgver=2026.06.25.r47.1137c9b
pkgrel=2
# 1: 2026-10-29, pkgver counts only the fixes commits of generic/ and relic/ (r9 after r11)
epoch=1
pkgdesc='Catppuccin GTK theme by Fausto-Korpsvart (archived upstream), with the relic GTK 3/4 geometry fixes'
arch=('any')
url="https://github.com/gaou-piou/${_repo}"
license=('GPL-3.0-only')
depends=('gnome-themes-extra')
optdepends=('gtk-engine-murrine: GTK 2 support')
makedepends=('git' 'sassc')
conflicts=('catppuccin-gtk-theme-git')
options=('!strip' '!debug' '!emptydirs')
source=("${_repo}-${_commit}.tar.gz::https://github.com/gaou-piou/${_repo}/archive/${_commit}.tar.gz")
sha256sums=('2d478e2e8c7540eba92fe668fbef0136d4b448410d41789483faf413befe687c')
# color schemes besides the default one
_schemes=(frappe macchiato)
# The fixes follow the main branch of gtk-theme-fixes, so a change there needs no package update;
# pkgver() records which commit a build took. local_build=true: they come from a gtk-theme-fixes/
# working tree in a parent directory of this PKGBUILD instead (uncommitted changes included).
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

# <theme commit date>.r<count>.<commit>: the commits of gtk-theme-fixes that change the files this
# package uses (generic/, relic/), so other themes' fixes leave the version alone
pkgver() {
  local fixes=gtk-theme-fixes
  if [[ ${local_build:-} == true ]]; then
    fixes=$(_local_fixes) || return 1
  fi
  printf '%s.r%s.%s' "$_date" "$(git -C "$fixes" rev-list --count HEAD -- generic relic)" \
    "$(git -C "$fixes" log -1 --format=%h --abbrev=7 HEAD -- generic relic)"
}

# Build-time questions. Each has a variable that answers it without asking (theme_colors,
# theme_accents, theme_modes, theme_sizes, theme_tweaks, mac_buttons, ...); otherwise makepkg asks
# on the terminal, and takes the default shown on Enter or when there is no terminal (chroot, CI,
# detached AUR helpers).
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

# succeeds for macOS-style window buttons, the default
_ask_mac_buttons() {
  local answer=${mac_buttons:-}
  if [[ -z $answer ]] && { : </dev/tty; } 2>/dev/null; then
    read -r -p "$_display window buttons: [n]ormal or [m]ac? [M/n] " answer </dev/tty >/dev/tty 2>&1 || true
  fi
  [[ ${answer,,} != @(n*|false) ]]
}

# the questions every theme has. Sets colors, accents, modes, sizes (arrays; the caller declares
# them). _ask_variants ACCENT...
_ask_variants() {
  local list
  list=$(_pick "${theme_colors:-}" "$_display colors" 'default' default "${_schemes[@]}") || return 1
  mapfile -t colors <<< "$list"
  [[ -n $list ]] || { error "$_display: choose at least one of the colors"; return 1; }
  list=$(_pick "${theme_accents:-}" "$_display accents" 'all' "$@") || return 1
  mapfile -t accents <<< "$list"
  [[ -n $list ]] || { error "$_display: choose at least one of the accents"; return 1; }
  list=$(_pick "${theme_modes:-}" "$_display modes" 'all' light dark) || return 1
  mapfile -t modes <<< "$list"
  [[ -n $list ]] || { error "$_display: choose at least one of the modes"; return 1; }
  list=$(_pick "${theme_sizes:-}" "$_display sizes" 'standard' standard compact) || return 1
  mapfile -t sizes <<< "$list"
  [[ -n $list ]] || { error "$_display: choose at least one of the sizes"; return 1; }
}

prepare() {
  local sass="${_repo}-${_commit}/themes/src/sass"
  local fixes=gtk-theme-fixes
  if [[ ${local_build:-} == true ]]; then
    local d
    d=$(_local_fixes) || return 1
    warning "local_build: fixes from $d (uncommitted changes included)"
    rm -rf "$fixes" && mkdir "$fixes"
    cp -r "$d/generic" "$d/relic" "$fixes/"
  fi

  cp "${fixes}/generic/fixes-3.0.scss" "${sass}/_fixes-3.0.scss"
  cp "${fixes}/generic/fixes-4.0.scss" "${sass}/_fixes-4.0.scss"
  cp "${fixes}/relic/fixes-variables.scss" "${sass}/_fixes-variables.scss"
  cp "${fixes}/relic/window-radius.scss" "${sass}/_relic-window-radius.scss"
  cp "${fixes}/relic/local-fixes-3.0.scss" "${sass}/_local-fixes-3.0.scss"
  cp "${fixes}/relic/local-fixes-4.0.scss" "${sass}/_local-fixes-4.0.scss"
  cp "${fixes}/relic/local-fixes-gnome-shell.scss" "${sass}/_local-fixes-gnome-shell.scss"
  # the window corner of the fixes (relic/window-radius.scss) in place of upstream's $roundness one
  sed -i "s/^\$window-radius: .*/@import 'relic-window-radius';/" "${sass}/_variables.scss"
  grep -q "^@import 'relic-window-radius';" "${sass}/_variables.scss"

  local f
  for f in "${_repo}-${_commit}/themes/src/main/gtk-3.0/"*.scss; do
    printf '\n%s\n' "@import '../../sass/fixes-variables';" "@import '../../sass/fixes-3.0';" "@import '../../sass/local-fixes-3.0';" >> "$f"
  done
  for f in "${_repo}-${_commit}/themes/src/main/gtk-4.0/"*.scss; do
    printf '\n%s\n' "@import '../../sass/fixes-variables';" "@import '../../sass/fixes-4.0';" "@import '../../sass/local-fixes-4.0';" >> "$f"
  done
  # GNOME Shell fixes (notification banner hover etc.), at the end of each shell entry file
  for f in "${_repo}-${_commit}/themes/src/main/gnome-shell/"*.scss; do
    printf '\n%s\n' "@import '../../sass/local-fixes-gnome-shell';" >> "$f"
  done
}

package() {
  cd "${_repo}-${_commit}"
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" README.md
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE

  local colors accents modes sizes tweaks list scheme size radius opacity args shell=() extra=()
  local all=(default blue green grey orange pink purple red teal yellow)
  [[ $_display != Catppuccin ]] ||
    all=(default blue flamingo green grey lavender maroon mauve peach pink red rosewater sapphire sky teal yellow)
  _ask_variants "${all[@]}" || return 1
  list=$(_pick "${theme_tweaks:-}" "$_display tweaks" 'none' black border float no-border files-legacy) || return 1
  mapfile -t tweaks <<< "$list"
  [[ -n $list ]] || tweaks=()
  radius=$(_ask_number "${theme_round:-}" "$_display widget radius in px, 3-32 (windows stay at 22)" 12 \
    '^([3-9]|[12][0-9]|3[012])$') || return 1
  opacity=$(_ask_number "${theme_opacity:-}" "$_display GNOME Shell panel opacity, 0-1" 0.85 \
    '^(0(\.[0-9]+)?|1(\.0+)?)$') || return 1
  # float and no-border are install.sh's GNOME Shell tweaks, the others its GTK ones
  for list in "${tweaks[@]}"; do
    case $list in
      float | no-border) shell+=("$list") ;;
      *) extra+=("$list") ;;
    esac
  done
  [[ $opacity == 0.85 ]] || shell+=(opacity "$opacity")
  [[ $radius == 12 ]] || extra+=(radius "$radius")
  if _ask_mac_buttons; then
    extra+=(macos)
  fi

  install -d "${pkgdir}/usr/share/themes"
  cd themes
  # one run per color scheme and size: install.sh applies either to every variant of a run
  for scheme in "${colors[@]}"; do
    for size in "${sizes[@]}"; do
      args=("${extra[@]}")
      [[ $scheme == default ]] || args+=("$scheme")
      BATCH_MODE=true TERM=${TERM:-dumb} ./install.sh \
        --dest "${pkgdir}/usr/share/themes" \
        -a "${accents[@]}" \
        --mode "${modes[@]}" \
        --size "$size" \
        ${shell[0]+--shell "${shell[@]}"} \
        ${args[0]+--tweaks "${args[@]}"}
    done
  done
}

# _ask_number PRESET QUESTION DEFAULT REGEX prints the answer
_ask_number() {
  local answer=$1
  if [[ -z $answer ]] && { : </dev/tty; } 2>/dev/null; then
    read -r -p "$2 [$3] " answer </dev/tty 2>/dev/tty || true
  fi
  answer=${answer:-$3}
  if ! [[ $answer =~ $4 ]]; then
    error "$2: '$answer' is not accepted"
    return 1
  fi
  printf '%s\n' "$answer"
}
