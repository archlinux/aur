# Maintainer: gaou-piou <i dot am dot piou at gmail dot com>
# Contributor: Mark Wagie <mark dot wagie at proton dot me>
pkgname=mactahoe-gtk-theme-fixed-git
_name=mactahoe-gtk-theme
pkgver=2026.09.10.r7.g1e45e19.f36.d1f5c0d
pkgrel=1
pkgdesc='MacTahoe GTK theme, with GTK 3/4 geometry fixes (window buttons, headerbars, Nautilus, Electron/Chromium titlebars)'
arch=('any')
url='https://github.com/vinceliuice/MacTahoe-gtk-theme'
license=('MIT')
depends=('gnome-themes-extra' 'gtk3')
makedepends=('git' 'gnome-shell' 'sassc')
optdepends=('gtk-engine-murrine: GTK 2 support')
provides=("${_name}")
conflicts=("${_name}" "${_name}-git")
options=('!strip' '!debug')
install="${_name}-fixed.install"
source=("${_name}::git+${url}.git")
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
# package uses (generic/, mactahoe/), so other themes' fixes leave the version alone
pkgver() {
  local fixes="$srcdir/gtk-theme-fixes"
  if [[ ${local_build:-} == true ]]; then
    fixes=$(_local_fixes) || return 1
  fi
  printf '%s.f%s.%s' \
    "$(git -C "$srcdir/${_name}" describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g')" \
    "$(git -C "$fixes" rev-list --count HEAD -- generic mactahoe)" \
    "$(git -C "$fixes" log -1 --format=%h --abbrev=7 HEAD -- generic mactahoe)"
}

prepare() {
  local fixes="$srcdir/gtk-theme-fixes"
  if [[ ${local_build:-} == true ]]; then
    local d
    d=$(_local_fixes) || return 1
    warning "local_build: fixes from $d (uncommitted changes included)"
    rm -rf "$fixes" && mkdir "$fixes"
    cp -r "$d/generic" "$d/mactahoe" "$fixes/"
  fi
  cd "${_name}"

  local sass=src/sass
  cp "${fixes}/generic/fixes-3.0.scss" "${sass}/_fixes-3.0.scss"
  cp "${fixes}/generic/fixes-4.0.scss" "${sass}/_fixes-4.0.scss"
  cp "${fixes}/mactahoe/fixes-variables.scss" "${sass}/_fixes-variables.scss"
  cp "${fixes}/mactahoe/local-fixes-4.0.scss" "${sass}/_local-fixes-4.0.scss"

  # install.sh also copies its gnome-theme-switcher app to /usr/bin as root (fakeroot counts),
  # outside $pkgdir: leave it out
  sed -i '/^  install_app$/d' install.sh

  # Firefox fixes (tweaks.sh -f copies customChrome.css into the profile)
  cat "${fixes}/mactahoe/local-fixes-firefox.css" >> other/firefox/customChrome.css

  # tweaks.sh -f has no alt option: use the alt titlebuttons to match install.sh -a alt
  sed -i -E 's|@import "parts/titlebutton-(light\|dark)\.css";|@import "parts/titlebutton-\1-alt.css";|' \
    other/firefox/MacTahoe/theme*.css

  # what tweaks.sh -e was used for: rounded maximized window and system icons
  sed -i -E 's|^/\*(@import "MacTahoe/(rounded-window-maximized\|system-icons)\.css";)|\1|' \
    other/firefox/userChrome*.css

  # the fixes are imported near the end of each GTK entry file, after the theme's own partials,
  # so they see its variables
  local f
  for f in src/main/gtk-3.0/*.scss; do
    sed -i "$(awk 'END { print NR - 6 }' "$f") a @import '../../sass/fixes-variables';" "$f"
    sed -i "$(awk 'END { print NR - 2 }' "$f") a @import '../../sass/fixes-3.0';" "$f"
  done
  for f in src/main/gtk-4.0/*.scss; do
    sed -i "$(awk 'END { print NR - 6 }' "$f") a @import '../../sass/fixes-variables';" "$f"
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../sass/fixes-4.0';" "$f"
    sed -i "$(awk 'END { print NR - 1 }' "$f") a @import '../../sass/local-fixes-4.0';" "$f"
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

package() {
  cd "${_name}"
  install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"

  install -d "${pkgdir}/usr/share/themes"
  local list colors accents tweaks args=() tweak
  list=$(_pick "${theme_colors:-}" 'MacTahoe colors' 'standard' \
    standard nord) || return 1
  mapfile -t colors <<< "$list"
  [[ -n $list ]] || { error 'MacTahoe: choose at least one of the colors'; return 1; }
  list=$(_pick "${theme_accents:-}" 'MacTahoe accents' 'all' \
    default blue purple pink red orange yellow green grey) || return 1
  mapfile -t accents <<< "$list"
  [[ -n $list ]] || { error 'MacTahoe: choose at least one of the accents'; return 1; }
  list=$(_pick "${theme_tweaks:-}" 'MacTahoe tweaks (solid: no transparency)' 'solid' \
    solid darker blur) || return 1
  mapfile -t tweaks <<< "$list"
  [[ -n $list ]] || tweaks=()
  local opacity=normal
  for tweak in "${tweaks[@]}"; do
    case $tweak in
      solid) opacity=solid ;;
      darker) args+=(--darkercolor) ;;
      blur) args+=(--blur) ;;
    esac
  done
  # alt (macOS-style) window buttons, GNOME Shell theme with a smaller font, rounded maximized windows
  # TERM: install.sh draws a spinner with setterm/tput, which fail without one (clean chroots)
  local value
  for value in "${accents[@]}"; do args+=(-t "$value"); done
  for value in "${colors[@]}"; do args+=(-s "$value"); done
  TERM=${TERM:-dumb} ./install.sh -o "$opacity" -a alt "${args[@]}" \
    --shell -smallerfont --roundedmaxwindow -d "${pkgdir}/usr/share/themes"

  # Firefox theme: tweaks.sh -f needs only these; each user installs it with mactahoe-firefox-theme
  local share="${pkgdir}/usr/share/${_name}"
  install -d "${share}/other"
  cp -r tweaks.sh libs "${share}"
  cp -r other/firefox "${share}/other"
  # tweaks.sh -f links the theme only into profile dirs with "default" in the name
  # (for config_dir in "$FIREFOX_DIR/"*"default"*), which skips the ones Firefox and Floorp 12
  # create now (xxxx.Profile 1): take the profiles from profiles.ini instead (fd 3: a command in
  # the loop must not read the list from stdin). Fails when upstream changed the loop.
  local lib="${share}/libs/lib-install.sh"
  cat > "${srcdir}/profile-dirs.sh" <<'EOF'
# Profile dirs of ${1}/profiles.ini; the "*default*" dirs when there is no profiles.ini
firefox_profile_dirs() {
  local base="${1}" dir
  if [[ -f "${base}/profiles.ini" ]]; then
    awk -F= -v base="${base}" '
      function emit() { if (path != "") print (rel == "0" ? path : base "/" path); path = ""; rel = "" }
      /^\[/ { emit(); inp = ($0 ~ /^\[Profile/); next }
      inp && $1 == "Path" { sub(/^[^=]*=/, ""); path = $0 }
      inp && $1 == "IsRelative" { rel = $2 }
      END { emit() }' "${base}/profiles.ini" |
      while IFS= read -r dir; do [[ -d "${dir}" ]] && echo "${dir}"; done
  else
    for dir in "${base}/"*"default"*; do [[ -d "${dir}" ]] && echo "${dir}"; done
  fi
}

EOF
  sed -i \
    -e '/^install_firefox_theme() {$/e cat "'"${srcdir}"'/profile-dirs.sh"' \
    -e '/^  for config_dir in "\${FIREFOX_DIR}\/"\*"default"\*; do$/,/^  done$/{
          s|^  for config_dir in .*; do$|  while IFS= read -r -u 3 config_dir; do|
          s|^  done$|  done 3< <(firefox_profile_dirs "${FIREFOX_DIR}")|
        }' "${lib}"
  grep -q 'read -r -u 3 config_dir' "${lib}" && grep -q '^firefox_profile_dirs()' "${lib}" || {
    error 'tweaks.sh -f profile loop not patched: upstream changed lib-install.sh'
    return 1
  }
  # -f never needs the sass options, and src/ is not shipped: drop the unconditional call
  sed -i '/^  customize_theme$/d' "${share}/tweaks.sh"
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/mactahoe-firefox-theme" <<EOF
#!/bin/sh
exec /usr/share/${_name}/tweaks.sh -f "\$@"
EOF
}
