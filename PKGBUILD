# Maintainer: gaou-piou <i dot am dot piou at gmail dot com>
pkgname=googledot-cursor-theme-extra
pkgver=2.0.0
pkgrel=1
pkgdesc="GoogleDot cursor theme in multiple colors: Black, Blue, Red, White and Pink"
arch=('any')
url="https://github.com/ful1e5/Google_Cursor"
license=('GPL-3.0-or-later')
makedepends=('chromium' 'nodejs' 'python-clickgen>2.0.0' 'yarn')
provides=("googledot-cursor-theme=$pkgver")
conflicts=('googledot-cursor-theme')
options=('!strip')
source=("googledot-cursor-theme-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('4e681d9c42e7ec1322953f4c4e1874f9d289c32e07893321dd44a0aa8c3be1f0')

# Colors shipped by upstream, built from its pre-rendered bitmaps
_upstream_colors=(Black Blue Red White)

# Extra colors, rendered from the SVG sources. One per line: [Name]='fill outline'
declare -gA _extra_colors=(
  [Pink]='#EC407A #FFFFFF'
)

# Print the colors to build, one per line.
# GOOGLEDOT_COLORS="Blue Pink" (or "all") skips the prompt. Without a terminal
# everything is built, so that unattended builds never hang.
_choose_colors() {
  local all=("${_upstream_colors[@]}" "${!_extra_colors[@]}")
  local answer="${GOOGLEDOT_COLORS:-}" ask=0 choice name i picked
  [[ -z $answer && -t 0 ]] && ask=1

  while true; do
    if (( ask )); then
      printf '\nAvailable colors:\n' >&2
      for i in "${!all[@]}"; do
        printf '  %d) %s\n' "$((i + 1))" "${all[i]}" >&2
      done
      printf 'Colors to build (numbers or names, space separated) [all]: ' >&2
      read -r answer || answer=
    fi

    picked=()
    for choice in ${answer//,/ }; do
      for i in "${!all[@]}"; do
        name=${all[i]}
        if [[ ${choice,,} == all || $choice == "$((i + 1))" || ${choice,,} == "${name,,}" ]]; then
          picked+=("$name")
          [[ ${choice,,} == all ]] || continue 2
        fi
      done
      [[ ${choice,,} == all ]] && continue
      printf 'Unknown color: %s\n' "$choice" >&2
      (( ask )) && continue 2
      return 1
    done

    (( ${#picked[@]} )) || picked=("${all[@]}")
    printf '%s\n' "${picked[@]}" | sort -u
    return
  done
}

prepare() {
  cd Google_Cursor-$pkgver
  # Render with the system Chromium instead of downloading one
  PUPPETEER_SKIP_CHROMIUM_DOWNLOAD=true \
    yarn install --frozen-lockfile --cache-folder "$srcdir/yarn-cache"

  # Add the small sizes for low density screens
  sed -i 's/^x11_sizes = \[/x11_sizes = [16, 20, /' build.toml
}

build() {
  cd Google_Cursor-$pkgver

  # Fail loudly if the list got lost, instead of packaging without the extra colors
  (( ${#_extra_colors[@]} )) || return 1

  # Some packages providing "chromium" install the binary under another name
  local browser selection name fill outline
  browser=$(command -v chromium || command -v vulcanium)
  selection=$(_choose_colors)
  echo "Building: ${selection//$'\n'/ }"

  rm -rf themes
  for name in $selection; do
    if [[ -n ${_extra_colors[$name]:-} ]]; then
      read -r fill outline <<< "${_extra_colors[$name]}"
      rm -rf "bitmaps/GoogleDot-$name"
      PUPPETEER_EXECUTABLE_PATH="$browser" \
        node_modules/.bin/cbmp -d svg -n "GoogleDot-$name" -bc "$fill" -oc "$outline"
    fi

    ctgen build.toml -p x11 -d "bitmaps/GoogleDot-$name" -n "GoogleDot-$name" \
      -c "$name cursor theme inspired on Google"
  done
}

package() {
  cd Google_Cursor-$pkgver
  install -d "$pkgdir/usr/share/icons"
  cp -r themes/GoogleDot-* "$pkgdir/usr/share/icons/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
