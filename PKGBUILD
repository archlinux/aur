# Maintainer: gaou-piou <i.am.piou@gmail.com>

pkgname=ttf-pliant-hinted
_nfver=3.5.1
_gfcommit=d50d12f162efc7bde4ce60f64b03949c56c9f317   # google/fonts: ofl/pliant
pkgver=1.000
pkgrel=2
pkgdesc='Pliant variable fonts (wght 100-900, wdth 100-125, Latin/Greek/Cyrillic, upright and italic) by Non Foundry, tuned with fonttune, optionally static / Nerd Fonts patched'
url='https://fonts.google.com/specimen/Pliant'
arch=('any')
license=('OFL-1.1')
depends=('fontconfig')
makedepends=('git' 'python' 'python-fonttools' 'python-freetype-py' 'python-skia-pathops' 'fontforge' 'parallel' 'ttfautohint' 'libarchive')
options=(!strip !zipman)
provides=('ttf-pliant')
conflicts=('ttf-pliant')
source=(
  "Pliant-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/pliant/Pliant%5Bwdth,wght%5D.ttf"
  "Pliant-Italic-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/pliant/Pliant-Italic%5Bwdth,wght%5D.ttf"
  "OFL-${_gfcommit:0:7}.txt::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/pliant/OFL.txt"
  "font-patcher-${_nfver}.zip::https://github.com/ryanoasis/nerd-fonts/releases/download/v${_nfver}/FontPatcher.zip"
  "fonttune::git+${FONTTUNE_REPO:-https://github.com/gaou-piou/fonttune.git}#${FONTTUNE_REF:-branch=main}"
  "README.md"
  "FEATURES.md"
)
noextract=("font-patcher-${_nfver}.zip")
sha256sums=('11cb215c4380f2e7e4cb40e38cf799cba36faf89dae69a688eb7cca6f30f0915'
            '11dea3b2bf84b9f3d059b30a49d578de1e708db6f934a6a29bd32de3d157d5f0'
            'b20d21c35b3cf632caee80c7aad2c74a2a405a70544acc561cce4a60238874ee'
            '42bcb32145499a35732274c7fc48deb434ad0d2e0e118f98527c1479c6fa251a'
            'SKIP'
            '30fca9490caa518104c724f56abb3f6dd2b7a116bd1cc84ab27e8304c9b0fa4a'
            '33a2f5801e9cbd79a43dc1436776c3cf84456147b0dc60561a23a6a3c8762bd2')

# Pliant (Non Foundry / Jona Saucedo, Google Fonts, OFL) is a sans-serif in two
# variable fonts (upright and italic), wght 100-900 and wdth 100-125. The
# default instance is Thin (wght 100). Latin, Greek (monotonic, polytonic incomplete), Cyrillic.
#
# Tuning (hinting, gasp, features, ...) is done by fonttune
# (https://github.com/gaou-piou/fonttune), which asks in prepare(); every key can
# be preset as FONTTUNE_<KEY>. Local testing: `FONTTUNE_DEV=true` (see
# _ft_local). See README.md and FEATURES.md.
#
#   NERD_PATCH=true              patch with Nerd Fonts glyphs (default false; asked on a TTY)
#   PL_VARIANT=variable|static  default variable (asked on a TTY)
#                  variable   the upstream variable fonts (fonttune cannot hint them)
#                  static     one TTF per weight, cut by `fonttune statics` and hinted on its own
#   STATIC_WEIGHTS="100 200 300 400 500 600 700 800 900"   wght values to cut
#   STATIC_WIDTHS="100 125"      wdth values to cut (default 100; others become
#                                their own family, e.g. "Pliant Expanded")
#   STATIC_ITALIC=true|false     also cut the italic (default true)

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

_ft_rev() { cat "$(_ft)/.rev" 2>/dev/null || git -C "$srcdir/fonttune" describe --always --dirty 2>/dev/null; }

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

prepare() {
  cd "$srcdir"
  _ft_local
  _ask NERD_PATCH "Patch with Nerd Fonts glyphs (forces static fonts)" n
  if [[ -z "${PL_VARIANT:-}" && -t 0 && "$NERD_PATCH" != true ]]; then
    read -r -p "[PL_VARIANT] variable or static (static: hinting possible) [variable] " PL_VARIANT
  fi
  PL_VARIANT="${PL_VARIANT:-variable}"
  case "$PL_VARIANT" in variable|static) ;;
    *) echo "Error: PL_VARIANT='$PL_VARIANT' invalid (variable|static)." >&2; exit 1 ;; esac
  if [[ "$NERD_PATCH" == true && "$PL_VARIANT" == variable ]]; then
    echo "==> Note: variable fonts cannot be Nerd-patched; using PL_VARIANT=static."
    PL_VARIANT=static
  fi
  STATIC_WEIGHTS="${STATIC_WEIGHTS:-100 200 300 400 500 600 700 800 900}"
  STATIC_WIDTHS="${STATIC_WIDTHS:-100}"
  STATIC_ITALIC="${STATIC_ITALIC:-true}"
  case "$STATIC_ITALIC" in true|false) ;;
    *) echo "Error: STATIC_ITALIC must be true or false." >&2; exit 1 ;; esac

  rm -rf "$srcdir/selected" "$srcdir/font-patcher"; mkdir -p "$srcdir/selected"
  if [[ "$PL_VARIANT" == variable ]]; then
    install -m644 "$srcdir/Pliant-${_gfcommit:0:7}.ttf" "$srcdir/selected/PliantVariable.ttf"
    install -m644 "$srcdir/Pliant-Italic-${_gfcommit:0:7}.ttf" "$srcdir/selected/PliantItalicVariable.ttf"
  else
    echo "==> Cutting static instances (weights: $STATIC_WEIGHTS; widths: $STATIC_WIDTHS)..."
    local _wd _s; local -a _st _in=("$srcdir/Pliant-${_gfcommit:0:7}.ttf")
    [[ "$STATIC_ITALIC" == true ]] && _in+=("$srcdir/Pliant-Italic-${_gfcommit:0:7}.ttf")
    for _wd in $STATIC_WIDTHS; do
      _st=(--family "Pliant" --weights "$STATIC_WEIGHTS" --axis "wdth=$_wd")
      case "$_wd" in
        100) ;;
        125) _st+=(--suffix "Expanded") ;;
        *) _st+=(--suffix "Width$_wd") ;;
      esac
      for _s in "${_in[@]}"; do
        python "$(_ft)/bin/fonttune" statics -o "$srcdir/selected" "${_st[@]}" "$_s"
      done
    done
  fi
  compgen -G "$srcdir/selected/*.ttf" >/dev/null || { echo "Error: no fonts produced." >&2; exit 1; }
  echo "$NERD_PATCH" > "$srcdir/.nerd"
  if [[ "$NERD_PATCH" == true ]]; then
    mkdir -p "$srcdir/font-patcher"
    bsdtar xf "$srcdir/font-patcher-${_nfver}.zip" -C "$srcdir/font-patcher"
  fi
  python "$(_ft)/bin/fonttune" configure --defaults clean \
    --save-to "$srcdir/fonttune.toml" "$srcdir/selected/"*.ttf
}

build() {
  local _src="$srcdir/selected"
  if [[ "$(< "$srcdir/.nerd")" == true ]]; then
    printf "%b" "\e[1;33m==> WARNING:\e[0m Patching with Nerd Fonts glyphs, this takes a while...\n"
    rm -rf "$srcdir/patched"; mkdir -p "$srcdir/patched"
    find "$srcdir/selected" -name '*.ttf' | sort | \
      parallel --will-cite -j"$(nproc)" python "$srcdir/font-patcher/font-patcher" \
        --variable-width-glyphs -q -c {} -out "$srcdir/patched" '>/dev/null'
    compgen -G "$srcdir/patched/*.ttf" >/dev/null || { echo "Error: font-patcher produced no output." >&2; exit 1; }
    parallel --will-cite -j"$(nproc)" python "$(_ft)/fonttune/steps/fix_names.py" ::: "$srcdir/patched/"*.ttf
    _src="$srcdir/patched"
  fi
  python "$(_ft)/bin/fonttune" run --config "$srcdir/fonttune.toml" --in-place \
    --fonts-conf "${PL_FONTS_CONF:-${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig/fonts.conf}" \
    --features-match '^Pliant' "$_src/"*.ttf
  echo "$_src" > "$srcdir/.out"
}

package() {
  local _src; _src=$(< "$srcdir/.out")
  local _fontdir="$pkgdir/usr/share/fonts/pliant"
  install -Dm644 -t "$_fontdir" "$_src/"*.ttf
  install -Dm644 "$srcdir/OFL-${_gfcommit:0:7}.txt" "$pkgdir/usr/share/licenses/$pkgname/OFL.txt"
  if [[ "$(< "$srcdir/.nerd")" == true ]]; then
    printf '%s\n' 'Nerd Fonts glyphs are licensed under their respective open-source licenses.' \
      'See https://github.com/ryanoasis/nerd-fonts for details.' \
      > "$pkgdir/usr/share/licenses/$pkgname/NERD-FONTS"
  fi
  install -d "$pkgdir/usr/share/doc/$pkgname"
  _ft_rev > "$pkgdir/usr/share/doc/$pkgname/FONTTUNE_REV" 2>/dev/null || true
  install -m644 "$srcdir/fonttune.toml" "$pkgdir/usr/share/doc/$pkgname/fonttune.toml"
  install -m644 "$srcdir/README.md" "$srcdir/FEATURES.md" "$pkgdir/usr/share/doc/$pkgname/"

  # Opt-in fontconfig snippet when the fonts carry ttfautohint bytecode.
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
