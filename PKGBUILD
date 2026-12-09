# Maintainer: Gaou Piou <i.am.piou@gmail.com>
pkgname=frostedglass-icon-theme
pkgver=6.0.48
pkgrel=2
pkgdesc="Frosted milky-glass icon theme for GNOME with selectable folder colours"
arch=('any')
url="https://www.gnome-look.org/p/2383782"
license=('AGPL-3.0-only')
install="$pkgname.install"
depends=('hicolor-icon-theme' 'gtk-update-icon-cache')
makedepends=('curl' 'jq' 'libarchive')
optdepends=('yaru-icon-theme: Yaru fallback icons (the theme inherits from Yaru)'
            'adwaita-icon-theme: fallback for icons not covered by FrostedGlass'
            'python-gobject: frostedglass_logo.py puts logos of uncovered apps on a tile'
            'gnome-shell: the bundled dynamic-icons extension (FROSTEDGLASS_ICONS=dynamic)')
options=('!strip')

# gnome-look/pling only hands out short-lived signed download URLs, so the
# archive cannot be listed in source=(). It is fetched at the start of build()
# through the project's OCS API and verified against the checksum below.
# When upstream releases a new version, bump pkgver and _sha256.
_project=2383782
_tarball="frostedglass-icon-theme-${pkgver}.tar.gz"
_sha256='1a88854175b31c2a54d65c8bbdab372d51112467d2c603a99b1584f31eb20499'

# Everything the theme itself carries is chosen at build time. When makepkg
# runs in a terminal you are asked; otherwise the defaults below are used.
#
#   FROSTEDGLASS_COLORS   which folder colours to install: "all", "none", or
#                         names separated by spaces/commas (e.g. "purple,teal-yaru").
#                         FrostedGlass with blue folders is always installed; every
#                         extra colour is a separate FrostedGlass-<Colour> theme
#                         (~5.5 MB each).
#   FROSTEDGLASS_BUTTON   "Show Applications" button: search-grid (default),
#                         rocket, squircle, dots, or a path to your own SVG
#   FROSTEDGLASS_ICONS    static (default) or dynamic (icons that change while an
#                         app is running; ships a GNOME Shell extension that has
#                         to be enabled once)
#
# Options that need the target user's own session (rewriting snap .desktop
# icons, painting logos of installed apps onto tiles) are not package options:
# run the shipped frostedglass_logo.py as that user afterwards.

_base=(blue teal green yellow orange red pink purple graphite dark)
_colors=()
for _c in "${_base[@]}"; do _colors+=("$_c" "${_c}-yaru"); done
_buttons=(search-grid rocket squircle dots)
_button_labels=(
  "A search field above two rows of three tile shapes (default)"
  "Chubby rocket with a flame – colourful in the dock"
  "3×3 grid of FrostedGlass tile shapes"
  "3×3 grid of dots"
)

_in_list() {
  local _x=$1 _v
  shift
  for _v in "$@"; do [[ "$_v" == "$_x" ]] && return 0; done
  return 1
}

_proper() {
  local IFS=- _p _x _out=()
  read -ra _p <<<"$1"
  for _x in "${_p[@]}"; do _out+=("${_x^}"); done
  echo "${_out[*]}"
}

_resolve_colors() {
  local _raw _tok _i _n=${#_colors[@]}
  _sel=()
  if [[ -z "${FROSTEDGLASS_COLORS:-}" && -t 0 ]]; then
    echo ""
    echo "══ frostedglass-icon-theme: folder colours ══"
    echo "  FrostedGlass (blue folders) is always installed. Extra colour"
    echo "  variants (~5.5 MB installed each):"
    for (( _i=0; _i<_n; _i++ )); do
      printf "    %2d) %s\n" "$((_i+1))" "${_colors[$_i]}"
    done
    read -r -p "  Colours (space-separated numbers or names, a = all, Enter = none) > " _raw || _raw=""
    FROSTEDGLASS_COLORS="${_raw:-none}"
  fi
  _raw="${FROSTEDGLASS_COLORS:-none}"; _raw="${_raw//,/ }"; _raw="${_raw,,}"
  case "$_raw" in
    none|"") ;;
    a|all) _sel=("${_colors[@]}") ;;
    *)
      for _tok in $_raw; do
        if [[ "$_tok" =~ ^[0-9]+$ ]]; then
          if (( _tok >= 1 && _tok <= _n )); then
            _tok="${_colors[$((_tok-1))]}"
          else
            echo "Error: colour number out of range: $_tok (1..$_n)" >&2; exit 1
          fi
        fi
        if [[ " ${_colors[*]} " == *" $_tok "* ]]; then
          [[ " ${_sel[*]-} " == *" $_tok "* ]] || _sel+=("$_tok")
        else
          echo "Error: unknown colour '$_tok' (available: ${_colors[*]})" >&2; exit 1
        fi
      done ;;
  esac
}

_resolve_button() {
  local _raw _ans _i _n=${#_buttons[@]}
  if [[ -z "${FROSTEDGLASS_BUTTON:-}" && -t 0 ]]; then
    echo ""
    echo "══ frostedglass-icon-theme: \"Show Applications\" button ══"
    for (( _i=0; _i<_n; _i++ )); do
      printf "    %d) %-11s %s\n" "$((_i+1))" "${_buttons[$_i]}" "${_button_labels[$_i]}"
    done
    printf "    %d) %-11s %s\n" "$((_n+1))" "file" "your own SVG file"
    read -r -p "  Button [1]: " _ans || _ans=1
    _ans="${_ans:-1}"
    if [[ "$_ans" =~ ^[0-9]+$ ]] && (( _ans >= 1 && _ans <= _n )); then
      FROSTEDGLASS_BUTTON="${_buttons[$((_ans-1))]}"
    elif [[ "$_ans" == "$((_n+1))" ]]; then
      read -r -e -p "  Path to the SVG file: " FROSTEDGLASS_BUTTON
    else
      FROSTEDGLASS_BUTTON="$_ans"
    fi
  fi

  _raw="${FROSTEDGLASS_BUTTON:-search-grid}"
  _raw="${_raw/#\~/$HOME}"
  if [[ -f "$_raw" ]]; then
    grep -qi '<svg' "$_raw" || { echo "Error: not an SVG file: $_raw" >&2; exit 1; }
    BUTTON=file; BUTTON_FILE="$_raw"; BUTTON_LABEL="file:$(basename "$_raw")"
  elif _in_list "$_raw" "${_buttons[@]}"; then
    BUTTON="$_raw"; BUTTON_FILE=""; BUTTON_LABEL="$_raw"
  else
    echo "Error: unknown button '$_raw' (available: ${_buttons[*]}, or a path to an SVG file)" >&2
    exit 1
  fi
}

_resolve_icons() {
  local _ans
  if [[ -z "${FROSTEDGLASS_ICONS:-}" && -t 0 ]]; then
    echo ""
    echo "══ frostedglass-icon-theme: icon behaviour ══"
    echo "    1) static      every icon is always the same (default)"
    echo "    2) dynamic     some icons change while the app runs (Files, Camera,"
    echo "                   Rhythmbox, Mixxx, video player, Transmission, OBS, Terminal);"
    echo "                   needs the bundled GNOME Shell extension and one logout"
    read -r -p "  Choice [1]: " _ans || _ans=1
    case "${_ans:-1}" in
      2|d|D|dynamic) FROSTEDGLASS_ICONS=dynamic ;;
      *) FROSTEDGLASS_ICONS=static ;;
    esac
  fi
  ICONS="${FROSTEDGLASS_ICONS:-static}"
  [[ "$ICONS" == static || "$ICONS" == dynamic ]] ||
    { echo "Error: unknown icon mode '$ICONS' (available: static, dynamic)" >&2; exit 1; }
}

_make_theme() {
  local _dir=$1 _color=$2 _t
  _t="$srcdir/dist/$_dir"
  cp -a "$srcdir/$_srcname/FrostedGlass" "$_t"

  cp -a "$srcdir/$_srcname/variants/folders/$_color/." "$_t/scalable/places/"
  [[ -d "$srcdir/$_srcname/variants/files/$_color/apps" ]] &&
    cp -a "$srcdir/$_srcname/variants/files/$_color/apps/." "$_t/scalable/apps/"
  if [[ "$ICONS" == dynamic ]]; then
    [[ -d "$srcdir/$_srcname/variants/files-dynamic/$_color/apps" ]] &&
      cp -a "$srcdir/$_srcname/variants/files-dynamic/$_color/apps/." "$_t/scalable/apps/"
    [[ -d "$srcdir/$_srcname/variants/dynamic/apps" ]] &&
      cp -a "$srcdir/$_srcname/variants/dynamic/apps/." "$_t/scalable/apps/"
  fi

  cp -a "$srcdir/$_srcname/variants/buttons" "$_t/buttons"
  cp -f "$srcdir/$_srcname/change-button.sh" "$_t/buttons/change-button.sh"
  if [[ "$BUTTON" == file ]]; then
    cp -f "$BUTTON_FILE" "$_t/buttons/custom.svg"
    cp -f "$_t/buttons/custom.svg" "$_t/symbolic/actions/view-app-grid-symbolic.svg"
  else
    cp -f "$_t/buttons/$BUTTON.svg" "$_t/symbolic/actions/view-app-grid-symbolic.svg"
  fi
  printf 'folders=%s\nskip=\nicons=%s\nbutton=%s\n' "$_color" "$ICONS" "$BUTTON_LABEL" \
    > "$_t/variant.conf"

  # Upstream copies the base index.theme as is, so every variant would show up
  # as "FrostedGlass" in theme pickers.
  sed -i -e "s/^Name=.*/Name=$_dir/" \
         -e "s/^Comment=.*/Comment=Frosted milky-glass icons in the style of macOS 27 for GNOME (${_color} folders)/" \
         "$_t/index.theme"
}

build() {
  cd "$srcdir"
  local _json _url _name
  _json=$(curl -fsSL -A "Mozilla/5.0" \
    "https://api.gnome-look.org/ocs/v1/content/data/${_project}?format=json")
  _url=$(printf '%s' "$_json" | jq -r '.data[0].downloadlink1 // empty')
  _name=$(printf '%s' "$_json" | jq -r '.data[0].downloadname1 // empty')
  [[ -n $_url ]] || { echo "Error: could not get a download URL for $_project" >&2; return 1; }
  [[ "$_name" == "$_tarball" ]] || {
    echo "Error: upstream now offers '$_name' instead of '$_tarball'; bump pkgver and _sha256" >&2
    return 1
  }
  curl -fSL --retry 3 -o "$_tarball" "$_url"
  echo "$_sha256  $_tarball" | sha256sum -c -
  bsdtar -xf "$_tarball"

  _srcname="frostedglass-icon-theme-${pkgver}"
  cd "$srcdir/$_srcname"
  rm -rf "$srcdir/dist" "$srcdir/ext"
  mkdir -p "$srcdir/dist"

  _resolve_colors
  _resolve_button
  _resolve_icons

  _make_theme "FrostedGlass" "blue"
  local _c _names=()
  for _c in "${_sel[@]}"; do
    _name="FrostedGlass-$(_proper "$_c")"
    _make_theme "$_name" "$_c"
    _names+=("$_name")
  done
  echo "==> Themes: FrostedGlass${_names[*]:+, ${_names[*]}} — button: $BUTTON_LABEL, icons: $ICONS"

  if [[ "$ICONS" == dynamic ]]; then
    install -dm755 "$srcdir/ext"
    cp -a "$srcdir/$_srcname/extension/frostedglass-dynamic-icons@frostedglass" "$srcdir/ext/"
  fi
}

package() {
  install -dm755 "$pkgdir/usr/share/icons"
  cp -a "$srcdir/dist/." "$pkgdir/usr/share/icons/"

  # Regenerated by the pacman hook provided by gtk-update-icon-cache.
  find "$pkgdir/usr/share/icons" -name 'icon-theme.cache' -delete
  find "$pkgdir/usr/share/icons" -xtype l -delete

  if [[ -d "$srcdir/ext" ]]; then
    install -dm755 "$pkgdir/usr/share/gnome-shell/extensions"
    cp -a "$srcdir/ext/." "$pkgdir/usr/share/gnome-shell/extensions/"
    install -Dm755 "$startdir/frostedglass-enable-dynamic-icons" \
      "$pkgdir/usr/bin/frostedglass-enable-dynamic-icons"
  fi

  install -Dm644 "$srcdir/frostedglass-icon-theme-${pkgver}/README.md" \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm755 "$srcdir/frostedglass-icon-theme-${pkgver}/frostedglass_logo.py" \
    "$pkgdir/usr/share/doc/$pkgname/frostedglass_logo.py"
}
