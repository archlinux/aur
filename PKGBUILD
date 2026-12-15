# Maintainer: gaou-piou <i.am.piou@gmail.com>

pkgname=ttf-ysabeau-infant-hinted
_ftapi=1       # fonttune API this PKGBUILD was written for; the build stops if main moved to another one
_nfver=3.5.1
_gfcommit=18d9634b309b4aefbb664f9e4d744556b890a960   # google/fonts: ofl/ysabeauinfant
pkgver=2.002
pkgrel=1
pkgdesc='Ysabeau Infant variable fonts (wght 1-1000, Latin/Greek/Cyrillic, upright and italic) by Christian Thalmann, tuned with fonttune, optionally static / Nerd Fonts patched'
url='https://fonts.google.com/specimen/Ysabeau+Infant'
arch=('any')
license=('OFL-1.1')
depends=('fontconfig')
makedepends=('git' 'python' 'python-fonttools' 'python-freetype-py' 'python-skia-pathops' 'fontforge' 'parallel' 'ttfautohint' 'libarchive')
options=(!strip !zipman)
provides=('ttf-ysabeau-infant')
conflicts=('ttf-ysabeau-infant')
source=(
  "YsabeauInfant-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/ysabeauinfant/YsabeauInfant%5Bwght%5D.ttf"
  "YsabeauInfant-Italic-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/ysabeauinfant/YsabeauInfant-Italic%5Bwght%5D.ttf"
  "OFL-${_gfcommit:0:7}.txt::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/ysabeauinfant/OFL.txt"
  "font-patcher-${_nfver}.zip::https://github.com/ryanoasis/nerd-fonts/releases/download/v${_nfver}/FontPatcher.zip"
  "fonttune::git+${FONTTUNE_REPO:-https://github.com/gaou-piou/fonttune.git}#${FONTTUNE_REF:-branch=main}"
  "README.md"
  "FEATURES.md"
)
noextract=("font-patcher-${_nfver}.zip")
sha256sums=('3c0cfd9022bc445d9234a6dd697134476a86dfdd00e6ad58078c17b65587f984'
            '1babfd11906d06d2ff9c4e1a26afd857e526f6059a7d4126eb4f5f8fbb04aa50'
            '1343b9162a2d24f685767766ea23a75a80b88ba13ba421244e65b72210578b78'
            '42bcb32145499a35732274c7fc48deb434ad0d2e0e118f98527c1479c6fa251a'
            'SKIP'
            'd813346ee80ae83ef1339ed8bfbcc70c1d2b85e13d01c73b775802e499d539c3'
            '4e3f34a3952b9cdf65bdcc1a68a426f7b44d15ccef5b02741d46789ca9885311')

# Ysabeau Infant (Christian Thalmann / Catharsis Fonts, OFL) is the Google Fonts
# "Infant" cut of Ysabeau: two variable fonts (upright and italic), one wght axis
# 1-1000, default 700, family "Ysabeau Infant". Latin, monotonic Greek and
# Cyrillic (no polytonic Greek). Google Fonts freezes the Infant features into
# the cmap: single-storey a and g, tailed l, script y, lining proportional
# figures. Sources are pinned to the google/fonts commit above (v2.002).
# Tuning (hinting, gasp, features, ...) is done by fonttune, which asks in
# prepare(); every key can be preset as FONTTUNE_<KEY>. Local testing:
# `FONTTUNE_DEV=true` (see _ft_local). See README.md and FEATURES.md.
#
#   YI_VARIANT=variable|static  default variable (asked on a TTY)
#                  variable   the two variable fonts as they are (fonttune cannot hint them)
#                  static     one TTF per weight, cut by `fonttune statics` and hinted on its own
#   STATIC_WEIGHTS="100 ... 900"  wght values to cut (default: all named instances)
#   STATIC_ITALIC=true|false     also cut the italic (default true)
#   NERD_PATCH=true              patch with Nerd Fonts glyphs (default false);
#                                font-patcher drops fvar/gvar, so this implies static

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

_check_fonttune() {
  local _api
  _api=$(sed -nE 's/^API *= *([0-9]+).*/\1/p' "$(_ft)/fonttune/__init__.py")
  if [[ "$_api" != "$_ftapi" ]]; then
    echo "Error: fonttune API is '${_api:-?}', this PKGBUILD expects $_ftapi." >&2
    echo "       Update the PKGBUILD for the new fonttune, or pin FONTTUNE_REF=tag=<last-good>." >&2
    exit 1
  fi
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

prepare() {
  cd "$srcdir"
  _ft_local
  _check_fonttune
  _ask NERD_PATCH "Patch with Nerd Fonts glyphs (forces static fonts)" n
  if [[ -z "${YI_VARIANT:-}" && -t 0 && "$NERD_PATCH" != true ]]; then
    read -r -p "[YI_VARIANT] variable or static (static: hinting possible) [variable] " YI_VARIANT
  fi
  YI_VARIANT="${YI_VARIANT:-variable}"
  case "$YI_VARIANT" in variable|static) ;;
    *) echo "Error: YI_VARIANT='$YI_VARIANT' invalid (variable|static)." >&2; exit 1 ;; esac
  if [[ "$NERD_PATCH" == true && "$YI_VARIANT" == variable ]]; then
    echo "==> Note: variable fonts cannot be Nerd-patched; using YI_VARIANT=static."
    YI_VARIANT=static
  fi
  STATIC_WEIGHTS="${STATIC_WEIGHTS:-100 200 300 400 500 600 700 800 900}"
  STATIC_ITALIC="${STATIC_ITALIC:-true}"
  case "$STATIC_ITALIC" in true|false) ;;
    *) echo "Error: STATIC_ITALIC must be true or false." >&2; exit 1 ;; esac

  rm -rf "$srcdir/selected" "$srcdir/font-patcher"; mkdir -p "$srcdir/selected"
  if [[ "$YI_VARIANT" == variable ]]; then
    install -m644 "$srcdir/YsabeauInfant-${_gfcommit:0:7}.ttf" "$srcdir/selected/YsabeauInfantVariable.ttf"
    install -m644 "$srcdir/YsabeauInfant-Italic-${_gfcommit:0:7}.ttf" "$srcdir/selected/YsabeauInfantItalicVariable.ttf"
  else
    echo "==> Cutting static instances (weights: $STATIC_WEIGHTS)..."
    local -a _st=(--family "Ysabeau Infant" --weights "$STATIC_WEIGHTS")
    python "$(_ft)/bin/fonttune" statics -o "$srcdir/selected" "${_st[@]}" \
      "$srcdir/YsabeauInfant-${_gfcommit:0:7}.ttf"
    if [[ "$STATIC_ITALIC" == true ]]; then
      python "$(_ft)/bin/fonttune" statics -o "$srcdir/selected" "${_st[@]}" \
        "$srcdir/YsabeauInfant-Italic-${_gfcommit:0:7}.ttf"
    fi
  fi
  compgen -G "$srcdir/selected/*.ttf" >/dev/null || { echo "Error: no fonts produced." >&2; exit 1; }
  printf '%s\n%s\n' "$NERD_PATCH" "$YI_VARIANT" > "$srcdir/.opts"
  if [[ "$NERD_PATCH" == true ]]; then
    mkdir -p "$srcdir/font-patcher"
    bsdtar xf "$srcdir/font-patcher-${_nfver}.zip" -C "$srcdir/font-patcher"
  fi
  python "$(_ft)/bin/fonttune" configure --defaults clean \
    --save-to "$srcdir/fonttune.toml" "$srcdir/selected/"*.ttf
}

build() {
  _check_fonttune
  local _src="$srcdir/selected"
  if [[ "$(sed -n 1p "$srcdir/.opts")" == true ]]; then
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
    --fonts-conf "${YI_FONTS_CONF:-${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig/fonts.conf}" \
    --features-match '^Ysabeau Infant' "$_src/"*.ttf
  echo "$_src" > "$srcdir/.out"
}

package() {
  local _src; _src=$(< "$srcdir/.out")
  local _fontdir="$pkgdir/usr/share/fonts/ysabeau-infant"
  install -Dm644 -t "$_fontdir" "$_src/"*.ttf
  install -Dm644 "$srcdir/OFL-${_gfcommit:0:7}.txt" "$pkgdir/usr/share/licenses/$pkgname/OFL.txt"
  if [[ "$(sed -n 1p "$srcdir/.opts")" == true ]]; then
    printf '%s\n' 'Nerd Fonts glyphs are licensed under their respective open-source licenses.' \
      'See https://github.com/ryanoasis/nerd-fonts for details.' \
      > "$pkgdir/usr/share/licenses/$pkgname/NERD-FONTS"
  fi

  install -d "$pkgdir/usr/share/doc/$pkgname"
  _ft_rev > "$pkgdir/usr/share/doc/$pkgname/FONTTUNE_REV" 2>/dev/null || true
  install -m644 "$srcdir/fonttune.toml" "$pkgdir/usr/share/doc/$pkgname/fonttune.toml"
  install -m644 "$srcdir/README.md" "$srcdir/FEATURES.md" "$pkgdir/usr/share/doc/$pkgname/"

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
