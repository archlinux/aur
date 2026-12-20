# Maintainer: mileswithtails_ <gabmaykin@bk.ru>

pkgname=utdr-soupgen-git
_pkgname=UTDR-SoupGen
pkgver=r244.9b64b6b
pkgrel=3
pkgdesc="Offline Undertale/Deltarune dialogue textbox generator (SoupGen)"
arch=('x86_64')
url="https://github.com/SoupTaels/UTDR-SoupGen"
license=('GPL-3.0-only')
depends=(
  'glibc'
  'gcc-libs'
  'zlib'
  'libglvnd'
  'glu'
  'libx11'
  'libxext'
  'libxfixes'
  'libxrandr'
  'libxcursor'
  'libxi'
  'libxinerama'
  'libxxf86vm'
  'alsa-lib'
  'openal'
  'libpulse'
  'libcurl-gnutls'
)
makedepends=('git' 'npm' 'nodejs>=22.13' 'ffmpeg' 'zip' 'unzip')
provides=('utdr-soupgen')
conflicts=('utdr-soupgen')
options=('!strip')
source=("git+https://github.com/SoupTaels/UTDR-SoupGen.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$_pkgname/UTDR Textbox Gen"
  local d base f
  for d in scripts/*/; do
    d=${d%/}
    base=${d##*/}
    f=$(find "$d" -maxdepth 1 -type f -name '*.gml' -printf '%f\n' | head -n 1)
    if [ -n "$f" ] && [ "$f" != "$base.gml" ] && \
       [ "${f%.gml}" = "$(printf '%s' "$base" | tr '[:upper:]' '[:lower:]')" ]; then
      mv "$d/$f" "$d/$base.gml"
    fi
  done

  if [ ! -f scripts/GMLive/GMLive.gml ] && [ -f scripts/GMLive/GMLive.fallback.gml ]; then
    cp scripts/GMLive/GMLive.fallback.gml scripts/GMLive/GMLive.gml
  fi

  sed -i 's/"option_linux_interpolate_pixels":true/"option_linux_interpolate_pixels":false/' \
    options/linux/options_linux.yy
  sed -i 's|"ForcedPrefabProjectReferences":\[\],|"ForcedPrefabProjectReferences":[{"link":"io.gamemaker.sdfshaders-1.0.0","name":"io.gamemaker.sdfshaders-1.0.0","path":"io.gamemaker.sdfshaders-1.0.0.yyp",}],|' \
    "UTDR Textbox Gen.yyp"
}

build() {
  cd "$srcdir/$_pkgname/UTDR Textbox Gen"
  export HOME="$srcdir/.home"
  export XDG_CACHE_HOME="$srcdir/.cache"
  export XDG_CONFIG_HOME="$srcdir/.config"
  mkdir -p "$HOME" "$XDG_CACHE_HOME" "$XDG_CONFIG_HOME" "$srcdir/dist"
  export DOTNET_SYSTEM_GLOBALIZATION_INVARIANT=1
  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  rm -rf "$srcdir/.cache/gm-cli"/build-gms2-*

  local _license_args=()
  if [[ -n "${GAMEMAKER_CLI_LICENSE:-}" ]]; then
    _license_args+=(--license "$GAMEMAKER_CLI_LICENSE")
  fi

  npx -y @gamemaker/gm-cli package \
    --target linux \
    --runtime vm \
    --config Default \
    --toolchain-options '{"linux": {"packageType": "zip"}}' \
    --cache-dir "$srcdir/.cache/gm-cli" \
    --verbose \
    "${_license_args[@]}" \
    --output "$srcdir/dist/utdr-soupgen.zip" \
    "UTDR Textbox Gen.yyp"
}

package() {
  install -d "$pkgdir/opt/utdr-soupgen"
  install -d "$pkgdir/usr/bin"
  install -d "$pkgdir/usr/share/applications"
  install -d "$pkgdir/usr/share/icons/hicolor/64x64/apps"
  install -d "$pkgdir/usr/share/licenses/$pkgname"

  if [ ! -f "$srcdir/dist/utdr-soupgen.zip" ]; then
    echo "ERROR: gm-cli did not produce $srcdir/dist/utdr-soupgen.zip" >&2
    return 1
  fi
  unzip -q "$srcdir/dist/utdr-soupgen.zip" -d "$pkgdir/opt/utdr-soupgen"
  if [ "$(find "$pkgdir/opt/utdr-soupgen" -mindepth 1 -maxdepth 1 -type d | wc -l)" -eq 1 ] && \
     [ -z "$(find "$pkgdir/opt/utdr-soupgen" -mindepth 1 -maxdepth 1 -type f | head -n 1)" ]; then
    local _inner
    _inner=$(find "$pkgdir/opt/utdr-soupgen" -mindepth 1 -maxdepth 1 -type d)
    shopt -s dotglob
    mv "$_inner"/* "$pkgdir/opt/utdr-soupgen"/
    rmdir "$_inner"
    shopt -u dotglob
  fi
  local _found=""
  _found=$(find "$pkgdir/opt/utdr-soupgen" -type f \
    \( -name "UTDR Textbox Gen" -o -name "UTDR_Textbox_Gen" -o -name "UTDRTextboxGen" \) \
    -print -quit)
  if [ -z "$_found" ]; then
    _found=$(find "$pkgdir/opt/utdr-soupgen" -maxdepth 2 -type f -perm -u+x -print -quit)
  fi
  if [ -z "$_found" ]; then
    echo "ERROR: No executable found in packaged build." >&2
    find "$pkgdir/opt/utdr-soupgen" -maxdepth 2 -print >&2
    return 1
  fi
  local _exe="${_found#"$pkgdir/opt/utdr-soupgen/"}"
  chmod +x "$_found"
  cat > "$pkgdir/usr/bin/utdr-soupgen" <<SH
#!/bin/sh
cd /opt/utdr-soupgen || exit 1
exec "/opt/utdr-soupgen/$_exe" "\$@"
SH
  chmod 755 "$pkgdir/usr/bin/utdr-soupgen"

  cat > "$pkgdir/usr/share/applications/utdr-soupgen.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=UTDR SoupGen
Comment=Undertale/Deltarune dialogue textbox generator
Exec=utdr-soupgen
Icon=utdr-soupgen
Terminal=false
Categories=Graphics;Utility;
StartupNotify=false
DESKTOP

  install -Dm644 "$srcdir/$_pkgname/UTDR Textbox Gen/options/linux/icons/64.png" \
    "$pkgdir/usr/share/icons/hicolor/64x64/apps/utdr-soupgen.png"
  install -Dm644 "$srcdir/$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
