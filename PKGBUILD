# Maintainer: riccardomarotti (rutilante on AUR)
# Generated from this template by .github/workflows/karere.yml.
pkgname=karere
pkgver=4.7.0
pkgrel=1
pkgdesc='A fast, native WhatsApp client for Linux with GTK4/LibAdwaita'
arch=('x86_64')
url='https://github.com/tobagin/karere'
license=('GPL-3.0-or-later')
options=('!lto' '!strip' '!debug')
conflicts=('karere-bin' 'karere-git' 'karere-custom-css' 'karere-custom-css-git')

depends=(
  'gtk4' 'libadwaita' 'glib2' 'gdk-pixbuf2' 'libepoxy'
  'hicolor-icon-theme' 'alsa-lib' 'at-spi2-core' 'cairo'
  'dbus' 'dconf' 'expat' 'fontconfig' 'graphene' 'harfbuzz'
  'lcms2' 'libcups' 'libdrm' 'libjpeg-turbo' 'libx11'
  'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
  'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss' 'openjpeg2'
  'pango' 'systemd-libs' 'wayland'
)
makedepends=(
  'meson' 'ninja' 'rust' 'cargo' 'cmake' 'pkgconf' 'gettext'
  'patchelf' 'desktop-file-utils' 'appstream' 'appstream-glib'
  'blueprint-compiler' 'python-gobject' 'unzip'
)
optdepends=(
  'hunspell: spell checking support'
  'libappindicator-gtk3: system tray support'
)

_cefdir='cef_binary_156.0.31+ge603d97+chromium-156.0.8078.100_linux64_minimal'
source=(
  "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  'cef_binary_156.0.31+ge603d97+chromium-156.0.8078.100_linux64_minimal.zip::https://github.com/tobagin/karere/releases/download/cef-156.0.31-proprietary-codecs/cef_binary_156.0.31%2Bge603d97%2Bchromium-156.0.8078.100_linux64_minimal.zip'
)
sha256sums=(
  'd756d26af2c140ca7b3b503e7494ff44d60ae3deba4fd4e209d8b4f644de7c2a'
  '7b4634eed06ff6a808eea3d2590b5ef0b914364077b44dbcfc6558a5de76fbbc'
)

prepare() {
  # Use the exact CEF build pinned by the upstream Flatpak manifest.
  local cef="$srcdir/$_cefdir"
  local flat="$srcdir/cef-flat"
  test -f "$cef/Release/libcef.so"
  mkdir -p "$flat"
  cp -a "$cef/include" "$cef/libcef_dll" "$cef/cmake" "$cef/CMakeLists.txt" "$flat/"
  cp -a "$cef/Release/." "$cef/Resources/." "$flat/"
  printf '{"type":"minimal","name":"%s.tar.bz2","sha1":"0000000000000000000000000000000000000000"}\n' "$_cefdir" > "$flat/archive.json"
}

_build_env() {
  export CEF_PATH="$srcdir/cef-flat"
  export RUSTFLAGS="--remap-path-prefix=$srcdir=/build"
  export PYTHON=/usr/bin/python3
  export PATH="/usr/bin:$PATH"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  _build_env
  meson setup build --prefix=/usr --bindir=lib/karere/cef --buildtype=release -Dprofile=default
  meson compile -C build
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  _build_env
  # Do not rebuild the always-stale Cargo target under fakeroot.
  DESTDIR="$pkgdir" meson install -C build --no-rebuild
  local real="$pkgdir/usr/lib/karere/cef/karere"
  test -x "$real"
  cp -a "$srcdir/$_cefdir/Release/." "$srcdir/$_cefdir/Resources/." "$pkgdir/usr/lib/karere/cef/"
  patchelf --set-rpath '$ORIGIN' "$real"
  test "$(patchelf --print-rpath "$real")" = '$ORIGIN'

  # Match the native layout used by karere-bin, including relative gettext lookups.
  install -d "$pkgdir/usr/share/karere" "$pkgdir/usr/bin"
  if [[ -d "$pkgdir/usr/share/locale" ]]; then
    mv "$pkgdir/usr/share/locale" "$pkgdir/usr/share/karere/locale"
  fi
  cat > "$pkgdir/usr/bin/karere" <<'EOF'
#!/bin/sh
cd /usr/share/karere || exit 1
exec /usr/lib/karere/cef/karere "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/karere"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/karere/LICENSE"

  test -f "$pkgdir/usr/lib/karere/cef/libcef.so"
  test -d "$pkgdir/usr/lib/karere/cef/locales"
  test -f "$pkgdir/usr/share/glib-2.0/schemas/io.github.tobagin.karere.gschema.xml"
  desktop-file-validate "$pkgdir/usr/share/applications/"*.desktop
  appstream-util validate-relax --nonet "$pkgdir/usr/share/metainfo/"*.xml
  local libs
  libs="$(ldd "$real")"
  if grep -q 'not found' <<< "$libs"; then
    printf '%s\n' "$libs" >&2
    return 1
  fi
}
