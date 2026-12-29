# Maintainer: gaou-piou <i.am.piou@gmail.com>

pkgname=ttf-mplus-1p-hinted
_nfver=3.5.1
_gfcommit=d50d12f162efc7bde4ce60f64b03949c56c9f317   # google/fonts: ofl/mplus1p
pkgver=1.062
pkgrel=2
pkgdesc='M PLUS 1p (Google Fonts), a Japanese gothic in seven weights with Latin/Greek/Cyrillic/Hebrew, tuned with fonttune (optionally Nerd Fonts patched)'
url='https://fonts.google.com/specimen/M+PLUS+1p'
arch=('any')
license=('OFL-1.1')
depends=('fontconfig')
makedepends=('git' 'python' 'python-fonttools' 'python-freetype-py' 'python-skia-pathops' 'fontforge' 'parallel' 'ttfautohint' 'libarchive')
options=(!strip !zipman)
provides=('ttf-mplus-1p')
conflicts=('ttf-mplus-1p')
source=(
  "MPLUS1p-Thin-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/mplus1p/MPLUS1p-Thin.ttf"
  "MPLUS1p-Light-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/mplus1p/MPLUS1p-Light.ttf"
  "MPLUS1p-Regular-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/mplus1p/MPLUS1p-Regular.ttf"
  "MPLUS1p-Medium-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/mplus1p/MPLUS1p-Medium.ttf"
  "MPLUS1p-Bold-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/mplus1p/MPLUS1p-Bold.ttf"
  "MPLUS1p-ExtraBold-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/mplus1p/MPLUS1p-ExtraBold.ttf"
  "MPLUS1p-Black-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/mplus1p/MPLUS1p-Black.ttf"
  "OFL-${_gfcommit:0:7}.txt::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/mplus1p/OFL.txt"
  "font-patcher-${_nfver}.zip::https://github.com/ryanoasis/nerd-fonts/releases/download/v${_nfver}/FontPatcher.zip"
  "fonttune::git+${FONTTUNE_REPO:-https://github.com/gaou-piou/fonttune.git}#${FONTTUNE_REF:-branch=main}"
  "README.md"
  "FEATURES.md"
)
noextract=("font-patcher-${_nfver}.zip")
sha256sums=('aa093fe44beb740d2730e0437bdd0bfeb57b526d30e8b2410e29ec6503434dd6'
            'e39fa39f8556c3fdf47e01f68915d8d17936107f33fbead6b1b40fcf605c118c'
            '2f294ad496432b1608f070d310e3aa2adcf1de4af429f4901df97ec4bd361ed1'
            '28b2f52a40ae988064810b71d67e127df75a16e08d7df4e192d1006e4075394f'
            '76eb077b0a31ca33ca40238e47da5a17e2786741607cec09678d7d2e5ab1afc1'
            'd17f745712668b0dcd95e42b3634a90a76195228d4abf88a0be8e98ddbc441b2'
            '815821a62ce085e453af318ca004768e336329d5a7d6f7bed272e97e7862d43e'
            'da15da6b1496d4de18f97e2ad1b722ef8a1c121149c2c93b2cf7eac6ac27b35c'
            '42bcb32145499a35732274c7fc48deb434ad0d2e0e118f98527c1479c6fa251a'
            'SKIP'
            '05ae5c36b6018b7e3b993b5fc98497c0a329a7306f8dcf24ca5cbc7d8164cefb'
            'bdfc9eddfb04519d4ac6e8c4e611da88393a984fce2d0e068052ff959223f01d')

# M PLUS 1p (Coji Morishita, M+ Fonts Project, OFL) is a Japanese gothic with
# Latin, Greek (with polytonic), Cyrillic and Hebrew, in seven static weights.
# No italic.
#
# Tuning (hinting, gasp, features, ...) is done by fonttune
# (https://github.com/gaou-piou/fonttune), which asks in prepare(); every key can
# be preset as FONTTUNE_<KEY>. Local testing: `FONTTUNE_DEV=true` (see
# _ft_local). See README.md and FEATURES.md.
#
#   NERD_PATCH=true              patch with Nerd Fonts glyphs (default false; asked on a TTY)
#   WEIGHTS="Thin Light Regular Medium Bold ExtraBold Black"   files to install (default all)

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
  local _w
  for _w in ${WEIGHTS:-Thin Light Regular Medium Bold ExtraBold Black}; do
    install -m644 "$srcdir/MPLUS1p-$_w-${_gfcommit:0:7}.ttf" "$srcdir/selected/MPLUS1p-$_w.ttf" \
      || { echo "Error: unknown weight '$_w'" >&2; exit 1; }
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
        --variable-width-glyphs -q -c {} -out "$srcdir/patched" '>/dev/null'
    compgen -G "$srcdir/patched/*.ttf" >/dev/null || { echo "Error: font-patcher produced no output." >&2; exit 1; }
    parallel --will-cite -j"$(nproc)" python "$(_ft)/fonttune/steps/fix_names.py" ::: "$srcdir/patched/"*.ttf
    _src="$srcdir/patched"
  fi
  python "$(_ft)/bin/fonttune" run --config "$srcdir/fonttune.toml" --in-place \
    --fonts-conf "${MP_FONTS_CONF:-${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig/fonts.conf}" \
    --features-match '^M PLUS 1p' "$_src/"*.ttf
  echo "$_src" > "$srcdir/.out"
}

package() {
  local _src; _src=$(< "$srcdir/.out")
  local _fontdir="$pkgdir/usr/share/fonts/mplus-1p"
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
