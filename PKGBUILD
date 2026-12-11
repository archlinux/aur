# Maintainer: Ron Asimi <ron.asimi@gmail.com>
pkgname=raveo-ttf-hinted
_raveover=2.0
_nfver=3.5.1
_ftapi=1       # fonttune API this PKGBUILD was written for; the build stops if main moved to another one
pkgver="${_raveover}"
pkgrel=1
pkgdesc='Raveo, a warm grotesque (variable, width axis, italics) derived from Inter, tuned with fonttune, optionally Nerd Fonts patched'
arch=('any')
url='https://github.com/jakubfoglar/raveo'
license=('custom:OFL')
depends=('fontconfig')
makedepends=('git' 'python' 'python-fonttools' 'python-freetype-py' 'python-skia-pathops' 'fontforge' 'parallel' 'ttfautohint' 'libarchive')
conflicts=('raveo-ttf')
source=(
  "Raveo-${_raveover}.zip::https://github.com/jakubfoglar/raveo/releases/download/v${_raveover}/Raveo-${_raveover}.zip"
  "font-patcher-$_nfver.zip::https://github.com/ryanoasis/nerd-fonts/releases/download/v$_nfver/FontPatcher.zip"
  "fonttune::git+${FONTTUNE_REPO:-https://github.com/gaou-piou/fonttune.git}#${FONTTUNE_REF:-branch=main}")
noextract=("font-patcher-$_nfver.zip")
sha256sums=('e205bd35ff8d32bb858f35446e3af94f35371efa56cbad5aabe1b948cd7fdf06' 'SKIP' 'SKIP')

# Raveo 2.0 ships desktop/variable/{Raveo-VF,Raveo-Italic-VF}.ttf (axes opsz 14-32,
# wght 300-900, wdth 60-125; the Display look is opsz, pango sets it from the point
# size) and 84 static TrueType (desktop/static: Regular, Narrow, Wide, each with a
# Display cut, upright and italic, Light to Black). The family is "Raveo" for every
# static (Narrow/Wide/Display are only in nameID 1/17), "Raveo Variable" for the VFs.
#   FONT_TYPE=variable|static   default variable (asked on a TTY); otf is the old
#                               name of static
#   WANT_ITALIC=true|false      the italics                       (default true)
#   WANT_DISPLAY=true|false     static only: the Display cuts     (default true)
#   WANT_WIDTHS=true|false      static only: Narrow and Wide      (default true)
# The statics are TrueType already, so fonttune's otf2ttf has nothing to do.
# NERD_PATCH=true needs static fonts (font-patcher destroys variable axes), so
# it implies FONT_TYPE=static; with all 84 styles it takes long: narrow the set
# with WANT_*. Everything else is asked by fonttune in prepare().

# Local fonttune, uncommitted edits included, only with FONTTUNE_DEV=true: the
# tree in FONTTUNE_DEV_DIR, else the one saved by `fonttune dev set [path]`, else
# ../fonttune next to this PKGBUILD, else (with a note) the git source. Unset or
# false (AUR helpers): always the git source. A missing tree never stops the
# build. The tree is copied to $srcdir/fonttune-local; the git source and
# .SRCINFO stay as they are.
_ft() { if [[ -d "$srcdir/fonttune-local" ]]; then echo "$srcdir/fonttune-local"; else echo "$srcdir/fonttune"; fi; }

_ft_local() {  # in prepare(): with FONTTUNE_DEV=true the local tree, if there is one
  local _dev=${FONTTUNE_DEV-} _cf=${XDG_CONFIG_HOME:-$HOME/.config}/fonttune/dev _t
  local -a _try=()
  rm -rf "$srcdir/fonttune-local"
  case "${_dev,,}" in
    true|1|yes|on) ;;
    ''|false|0|no|off) return 0 ;;
    *) echo "==> fonttune: FONTTUNE_DEV=$_dev is not true/false: building with the git source" \
         "(the tree goes in FONTTUNE_DEV_DIR or \`fonttune dev set\`)" >&2
       return 0 ;;
  esac
  [[ -n "${FONTTUNE_DEV_DIR-}" ]] && _try+=("$FONTTUNE_DEV_DIR")
  [[ -r "$_cf" ]] && _try+=("$(<"$_cf")")
  _try+=("$(realpath -m "$startdir/../fonttune")")
  for _t in "${_try[@]}" ''; do
    [[ -n "$_t" && -f "$_t/fonttune/__init__.py" ]] && break
  done
  if [[ -z "$_t" ]]; then
    echo "==> fonttune: FONTTUNE_DEV=$_dev but no fonttune tree at ${_try[*]}: building with the git source" >&2
    return 0
  fi
  mkdir "$srcdir/fonttune-local"
  tar -C "$_t" --exclude=.git --exclude=__pycache__ -cf - . | tar -C "$srcdir/fonttune-local" -xf -
  echo "local:$(git -C "$_t" describe --always --dirty 2>/dev/null || echo "$_t")" \
    > "$srcdir/fonttune-local/.rev"
  echo "==> fonttune: LOCAL tree $_t ($(<"$srcdir/fonttune-local/.rev"))" >&2
}

_ask() {  # _ask VAR "question" default(y|n): only on a TTY and when VAR is unset
  local _v="$1" _a
  [[ -n "${!_v:-}" ]] && return 0
  if [[ -t 0 ]]; then
    read -r -p "[$_v] $2 [$3] " _a
    _a="${_a:-$3}"
  else
    _a="$3"
  fi
  [[ "$_a" =~ ^[yYtT] ]] && printf -v "$_v" true || printf -v "$_v" false
}

_ft_rev() { cat "$(_ft)/.rev" 2>/dev/null || git -C "$srcdir/fonttune" describe --always --dirty 2>/dev/null; }

_check_fonttune() {
  local _api
  _api=$(sed -nE 's/^API *= *([0-9]+).*/\1/p' "$(_ft)/fonttune/__init__.py")
  if [[ "$_api" != "$_ftapi" ]]; then
    echo "Error: fonttune API is '${_api:-?}', this PKGBUILD expects $_ftapi." >&2
    echo "       Update the PKGBUILD or pin FONTTUNE_REF=tag=<last-good>." >&2
    exit 1
  fi
}

prepare() {
  _ft_local
  _check_fonttune
  if [[ -z "${NERD_PATCH:-}" && -t 0 ]]; then
    local _a
    read -r -p "[NERD_PATCH] Patch with Nerd Fonts glyphs [y/N] " _a
    [[ "$_a" =~ ^[yY] ]] && NERD_PATCH=true
  fi
  NERD_PATCH="${NERD_PATCH:-false}"
  if [[ "$NERD_PATCH" == true ]]; then
    FONT_TYPE=static
  elif [[ -z "${FONT_TYPE:-}" && -t 0 ]]; then
    local _a
    read -r -p "[FONT_TYPE] variable or static TrueType (static: pixel grid possible) [V/s] " _a
    [[ "$_a" =~ ^[sSoO] ]] && FONT_TYPE=static
  fi
  FONT_TYPE="${FONT_TYPE:-variable}"
  [[ "$FONT_TYPE" == otf ]] && FONT_TYPE=static
  [[ "$FONT_TYPE" == variable || "$FONT_TYPE" == static ]] || { echo "Error: FONT_TYPE must be variable or static" >&2; exit 1; }
  _ask WANT_ITALIC "Include the italics" y
  if [[ "$FONT_TYPE" == static ]]; then
    _ask WANT_DISPLAY "Include the Display cuts" y
    _ask WANT_WIDTHS "Include Narrow and Wide" y
  fi
  printf '%s\n%s\n' "$NERD_PATCH" "$FONT_TYPE" > "$srcdir/.opts"

  local _d="$srcdir/Raveo-$_raveover/desktop" _f _b
  rm -rf "$srcdir/selected" "$srcdir/font-patcher"; mkdir -p "$srcdir/selected"
  if [[ "$FONT_TYPE" == variable ]]; then
    for _f in "$_d"/variable/*.ttf; do
      [[ "$WANT_ITALIC" != true && "$_f" == *Italic* ]] && continue
      cp "$_f" "$srcdir/selected/"
    done
  else
    for _f in "$_d"/static/*.ttf; do
      _b=${_f##*/}
      [[ "$WANT_ITALIC" != true && "$_b" == *Italic.ttf ]] && continue
      [[ "$WANT_DISPLAY" != true && "$_b" == Raveo-Display* ]] && continue
      [[ "$WANT_WIDTHS" != true && ( "$_b" == *Narrow* || "$_b" == *Wide* ) ]] && continue
      cp "$_f" "$srcdir/selected/"
    done
  fi
  compgen -G "$srcdir/selected/*.ttf" >/dev/null || { echo "Error: no fonts selected. Has the zip layout changed?" >&2; exit 1; }
  if [[ "$NERD_PATCH" == true ]]; then
    mkdir -p "$srcdir/font-patcher"
    bsdtar xf "$srcdir/font-patcher-$_nfver.zip" -C "$srcdir/font-patcher"
  fi
  python "$(_ft)/bin/fonttune" configure --defaults clean \
    --save-to "$srcdir/fonttune.toml" "$srcdir/selected/"*
}

build() {
  _check_fonttune
  local _src="$srcdir/selected"
  if [[ "$(sed -n 1p "$srcdir/.opts")" == true ]]; then
    printf "%b" "\e[1;33m==> WARNING:\e[0m Patching with Nerd Fonts glyphs, this takes a while...\n"
    rm -rf "$srcdir/patched"; mkdir -p "$srcdir/patched"
    find "$srcdir/selected" -name '*.ttf' -print0 | sort -z | \
      parallel --will-cite -0 -j"$(nproc)" python "$srcdir/font-patcher/font-patcher" \
        --variable-width-glyphs -q -c {} -out "$srcdir/patched" '>/dev/null'
    compgen -G "$srcdir/patched/*.ttf" >/dev/null || { echo "Error: font-patcher produced no output." >&2; exit 1; }
    parallel --will-cite -j"$(nproc)" python "$(_ft)/fonttune/steps/fix_names.py" ::: "$srcdir/patched/"*.ttf
    _src="$srcdir/patched"
  fi
  python "$(_ft)/bin/fonttune" run --config "$srcdir/fonttune.toml" --in-place \
    --fonts-conf "${RAVEO_FONTS_CONF:-${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig/fonts.conf}" \
    --features-match '^Raveo' "$_src/"*
  echo "$_src" > "$srcdir/.out"
}

package() {
  local _src; _src=$(< "$srcdir/.out")
  local _fontdir="$pkgdir/usr/share/fonts/raveo"
  local _f
  for _f in "$_src"/*.otf "$_src"/*.ttf; do
    [[ -f "$_f" ]] && install -Dm644 -t "$_fontdir" "$_f"
  done
  compgen -G "$_fontdir/*" >/dev/null || { echo "Error: no fonts installed from $_src." >&2; exit 1; }
  install -Dm644 "$srcdir/Raveo-$_raveover/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
  install -d "$pkgdir/usr/share/doc/$pkgname"
  _ft_rev > "$pkgdir/usr/share/doc/$pkgname/FONTTUNE_REV" 2>/dev/null || true
  install -m644 "$srcdir/fonttune.toml" "$pkgdir/usr/share/doc/$pkgname/fonttune.toml"

  if grep -q '^hint = "[a-z]' "$srcdir/fonttune.toml"; then
    install -d "$pkgdir/usr/share/fontconfig/conf.avail"
    python "$(_ft)/bin/fonttune" hintconf --name "$pkgname" \
      -o "$pkgdir/usr/share/fontconfig/conf.avail/80-$pkgname.conf" "$_fontdir/"*.ttf
    chmod 644 "$pkgdir/usr/share/fontconfig/conf.avail/80-$pkgname.conf"
  fi

  # Opt-in hintnone snippet (fonttune nohint): these families drawn unhinted, the
  # outlines as designed and only anti-aliased (as macOS draws them). Every
  # built font is named, variable ones too. Enable it by linking it into conf.d.
  if grep -q '^nohint = true' "$srcdir/fonttune.toml"; then
    install -d "$pkgdir/usr/share/fontconfig/conf.avail"
    python "$(_ft)/bin/fonttune" hintconf --style none --name "$pkgname" \
      -o "$pkgdir/usr/share/fontconfig/conf.avail/81-$pkgname-nohint.conf" "$_fontdir/"*.[ot]tf
    chmod 644 "$pkgdir/usr/share/fontconfig/conf.avail/81-$pkgname-nohint.conf"
    echo "==> nohint: ships conf.avail/81-$pkgname-nohint.conf (hintstyle=hintnone for these families; off until enabled):"
    echo "    sudo ln -s /usr/share/fontconfig/conf.avail/81-$pkgname-nohint.conf /etc/fonts/conf.d/ && fc-cache -f"
  fi
}
