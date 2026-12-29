# Maintainer: gaou-piou <i.am.piou@gmail.com>

pkgname=ttf-iosevka-charon-hinted
_nfver=3.5.1
pkgver=34.801
pkgrel=2
pkgdesc='Iosevka Charon, a quasi-proportional Iosevka variant with programming ligatures, tuned with fonttune (optionally Nerd Fonts patched)'
url='https://github.com/jul-sh/iosevka-charon'
arch=('any')
license=('OFL-1.1')
depends=('fontconfig')
makedepends=('git' 'python' 'python-fonttools' 'python-freetype-py' 'python-skia-pathops' 'fontforge' 'parallel' 'ttfautohint' 'libarchive')
options=(!strip !zipman)
provides=('ttf-iosevka-charon')
conflicts=('ttf-iosevka-charon')
source=(
  "iosevka-charon-${pkgver}.zip::https://github.com/jul-sh/iosevka-charon/releases/download/v${pkgver}/iosevka-charon.zip"
  "font-patcher-${_nfver}.zip::https://github.com/ryanoasis/nerd-fonts/releases/download/v${_nfver}/FontPatcher.zip"
  "fonttune::git+${FONTTUNE_REPO:-https://github.com/gaou-piou/fonttune.git}#${FONTTUNE_REF:-branch=main}"
  "graft_nerd.py"
  "README.md"
  "FEATURES.md"
)
noextract=("font-patcher-${_nfver}.zip")
sha256sums=('e00b1c41d69f045be34eda028959bf94367d0b053fe7e2bd4ccab8b1aa58ed32'
            '42bcb32145499a35732274c7fc48deb434ad0d2e0e118f98527c1479c6fa251a'
            'SKIP'
            '2c1b44cb2c5748cffd82e780863bb1ada259d3bbffd04f299bb721c2ff9993e5'
            'd72d6ed1047e9baa62ddd27d4cf326b51a8d851fcf71069f15b033db6e680291'
            '30743881fc349152bfbdcf87bbad736ad23643e1fce8c92a495e4d83f4ce95aa')

# Iosevka Charon (Juliette Pluto, built on Iosevka by Belleve Invis, OFL) is a
# quasi-proportional cut of Iosevka: Light, Regular, Medium and Bold, each with
# italic. The files come from the upstream release, which is newer than the
# Google Fonts copy (34.100, no calt/dlig). The Mono family is not packaged.
#
# Tuning (hinting, gasp, features, ...) is done by fonttune
# (https://github.com/gaou-piou/fonttune), which asks in prepare(); every key can
# be preset as FONTTUNE_<KEY>. Local testing: `FONTTUNE_DEV=true` (see
# _ft_local). See README.md and FEATURES.md.
#
#   NERD_PATCH=true              patch with Nerd Fonts glyphs (default false; asked on a TTY)
#   WEIGHTS="Light Regular Medium Bold"   files to install (default all)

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
  _ft_local
  _ask NERD_PATCH "Patch with Nerd Fonts glyphs" n
  rm -rf "$srcdir/selected" "$srcdir/font-patcher"; mkdir -p "$srcdir/selected"
  local _w _s
  for _w in ${WEIGHTS:-Light Regular Medium Bold}; do
    case "$_w" in Light|Regular|Medium|Bold) ;;
      *) echo "Error: unknown weight '$_w'" >&2; exit 1 ;; esac
    _s="${_w}Italic"; [[ "$_w" == Regular ]] && _s=Italic
    install -m644 "$srcdir/iosevkacharon/IosevkaCharon-$_w.ttf" \
      "$srcdir/iosevkacharon/IosevkaCharon-$_s.ttf" "$srcdir/selected/"
  done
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
        --variable-width-glyphs -q -c {} -out "$srcdir/patched/{/.}" '>/dev/null'
    # one directory per input, to pair each patched file with its original
    local _f; local -a _out
    for _f in "$srcdir/selected/"*.ttf; do
      _out=("$srcdir/patched/$(basename "$_f" .ttf)/"*.ttf)
      [[ -f "${_out[0]}" ]] || { echo "Error: font-patcher produced no output for ${_f##*/}." >&2; exit 1; }
      # keeps the upstream GPOS, which the patched file has lost (see graft_nerd.py)
      python "$srcdir/graft_nerd.py" "$_f" "${_out[0]}"
      mv "${_out[0]}" "$srcdir/patched/"
    done
    parallel --will-cite -j"$(nproc)" python "$(_ft)/fonttune/steps/fix_names.py" ::: "$srcdir/patched/"*.ttf
    _src="$srcdir/patched"
  fi
  python "$(_ft)/bin/fonttune" run --config "$srcdir/fonttune.toml" --in-place \
    --fonts-conf "${IC_FONTS_CONF:-${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig/fonts.conf}" \
    --features-match '^Iosevka Charon' "$_src/"*.ttf
  echo "$_src" > "$srcdir/.out"
}

package() {
  local _src; _src=$(< "$srcdir/.out")
  local _fontdir="$pkgdir/usr/share/fonts/iosevka-charon"
  install -Dm644 -t "$_fontdir" "$_src/"*.ttf
  install -Dm644 "$srcdir/OFL.txt" "$pkgdir/usr/share/licenses/$pkgname/OFL.txt"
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
