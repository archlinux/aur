# Maintainer: gaou-piou <i.am.piou@gmail.com>

pkgname=ttf-gothic-a1-hinted
_nfver=3.5.1
_gfcommit=d50d12f162efc7bde4ce60f64b03949c56c9f317   # google/fonts: ofl/gothica1
pkgver=2.50
pkgrel=2
pkgdesc='Gothic A1 (Google Fonts), a Korean sans-serif in nine weights with Latin/Greek/Cyrillic, tuned with fonttune (optionally Nerd Fonts patched)'
url='https://fonts.google.com/specimen/Gothic+A1'
arch=('any')
license=('OFL-1.1')
depends=('fontconfig')
makedepends=('git' 'python' 'python-fonttools' 'python-freetype-py' 'python-skia-pathops' 'fontforge' 'parallel' 'ttfautohint' 'libarchive')
options=(!strip !zipman)
provides=('ttf-gothic-a1')
conflicts=('ttf-gothic-a1')
source=(
  "GothicA1-Thin-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-Thin.ttf"
  "GothicA1-ExtraLight-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-ExtraLight.ttf"
  "GothicA1-Light-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-Light.ttf"
  "GothicA1-Regular-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-Regular.ttf"
  "GothicA1-Medium-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-Medium.ttf"
  "GothicA1-SemiBold-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-SemiBold.ttf"
  "GothicA1-Bold-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-Bold.ttf"
  "GothicA1-ExtraBold-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-ExtraBold.ttf"
  "GothicA1-Black-${_gfcommit:0:7}.ttf::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/GothicA1-Black.ttf"
  "OFL-${_gfcommit:0:7}.txt::https://raw.githubusercontent.com/google/fonts/${_gfcommit}/ofl/gothica1/OFL.txt"
  "font-patcher-${_nfver}.zip::https://github.com/ryanoasis/nerd-fonts/releases/download/v${_nfver}/FontPatcher.zip"
  "fonttune::git+${FONTTUNE_REPO:-https://github.com/gaou-piou/fonttune.git}#${FONTTUNE_REF:-branch=main}"
  "README.md"
  "FEATURES.md"
)
noextract=("font-patcher-${_nfver}.zip")
sha256sums=('2caee77c0db6afe1cd759c547537361ce66945e7d6fef0f14a9a35fbb4581bb6'
            '3de01e7b6bc0fdd494fa4de0677e67a73a6ae907537bb4c5f355d9c966e2ebfd'
            '927826b1e23366327ebe53d4675a87938ee90b77104cb794087b5138588b53f4'
            '211151bea98098c579610ab1114bb1bfe909057207db561f357b896d076c21ac'
            'c8a0eb56fa6b13448688fed0799d503fe536a8c6b7acfafdfd580edb9c4c2192'
            '7ee3063f2d626936d8a59dfa21525e7ed19b4e89e8fbb0ea5a924cad9b0cc1f4'
            '2e883fa0ae548000996258b4101f2bb732a28b197264f49621a2cb16d6e9f126'
            '37a65353a646fea5a1ac90585d1bb8f9b997ecae0b79c4f1f187566f910e3f9d'
            '6398ff5c6923c74cb453390892dcb982ec0a6c43b35da8590a8f32702d8c079d'
            'ed95c33f80ccca002e3a360b683c43368f9c5eb024e5b992abb51af3c10b59bc'
            '42bcb32145499a35732274c7fc48deb434ad0d2e0e118f98527c1479c6fa251a'
            'SKIP'
            '715d3bf902f31a7d8494e88bd6115afca25cd32f229cf3e7f8360036b4766df1'
            '9535d774645f2ffe3a9744c5b19a3d9c244f25a12df636e2fd4e8753e4d0fdcb')

# Gothic A1 (HanYang I&C, Google Fonts, OFL) is a Korean sans-serif with all
# 11172 Hangul syllables, Latin, Greek (with polytonic), Cyrillic and kana, in
# nine static weights. No italic.
#
# Tuning (hinting, gasp, features, ...) is done by fonttune
# (https://github.com/gaou-piou/fonttune), which asks in prepare(); every key can
# be preset as FONTTUNE_<KEY>. Local testing: `FONTTUNE_DEV=true` (see
# _ft_local). See README.md and FEATURES.md.
#
#   NERD_PATCH=true              patch with Nerd Fonts glyphs (default false; asked on a TTY)
#   WEIGHTS="Thin ExtraLight Light Regular Medium SemiBold Bold ExtraBold Black"   files to install (default all)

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
  for _w in ${WEIGHTS:-Thin ExtraLight Light Regular Medium SemiBold Bold ExtraBold Black}; do
    install -m644 "$srcdir/GothicA1-$_w-${_gfcommit:0:7}.ttf" "$srcdir/selected/GothicA1-$_w.ttf" \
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
    --fonts-conf "${GA_FONTS_CONF:-${XDG_CONFIG_HOME:-$HOME/.config}/fontconfig/fonts.conf}" \
    --features-match '^Gothic A1' "$_src/"*.ttf
  echo "$_src" > "$srcdir/.out"
}

package() {
  local _src; _src=$(< "$srcdir/.out")
  local _fontdir="$pkgdir/usr/share/fonts/gothic-a1"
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
