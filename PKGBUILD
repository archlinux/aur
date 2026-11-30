# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=ares-commander
pkgver=2021.3.1.4338
pkgrel=1
pkgdesc="DWG compatible 2D and 3D CAD software"
url="https://www.graebert.com/cad-software/ares-commander/"
arch=(x86_64)
license=(LicenseRef-Graebert)
depends=(
  alsa-lib
  dbus
  expat
  fontconfig
  freetype2
  glib2
  glibc
  harfbuzz
  hicolor-icon-theme
  libcups
  libevent
  libgcc
  libglvnd
  libice
  libpulse
  libsm
  libstdc++
  libx11
  libxcb
  libxkbcommon
  libxkbcommon-x11
  libxml2-legacy
  libxrender
  libxslt
  libxss
  minizip
  nspr
  nss
  opus
  pcre
  util-linux-libs
  zlib
)
# Prebuilt binaries; do not strip them or make a debug package.
options=(!strip !debug)
# The product year can differ from the version year
_year=2022
_app=ARES-Commander-$_year
source=("https://files.graebert.com/ares/$pkgver/$_app-$pkgver-64.tbz2")
sha256sums=('2025d3a10290a28321103213fdeadefcb0c51ee2dde609621aca97e8e48fe0ca')

package() {
  cd "$_app-$pkgver-64/opt/graebert-gmbh/$_app"
  install -d "$pkgdir/opt/$pkgname"
  cp -a --no-preserve=ownership . "$pkgdir/opt/$pkgname"

  # Some libraries link the Debian or Ubuntu file names
  ln -s /usr/lib/libpcre.so.1 "$pkgdir/opt/$pkgname/Libraries/libpcre.so.3"
  ln -s /usr/lib/libevent-2.1.so.7 "$pkgdir/opt/$pkgname/Libraries/libevent-2.1.so.6"

  # The license activation writes here, as the user
  install -dm1777 "$pkgdir/var/opt/graebert-gmbh/ares-commander-edition/licence"

  # Upstream starts the binary from its directory, so use a script
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/$pkgname" <<EOF
#!/bin/sh
# Make path arguments absolute, because the work directory changes
for a; do
  shift
  [ -e "\$a" ] && a=\$(realpath -- "\$a")
  set -- "\$@" "\$a"
done
# The bundled Qt 5.9 has only the xcb platform plugin
export QT_QPA_PLATFORM=xcb
cd "/opt/$pkgname/Linux" && exec "./$_app" "\$@"
EOF

  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$pkgname.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=ARES Commander
GenericName=CAD Software
Comment=Create and edit DWG and DXF drawings
Exec=$pkgname %F
Icon=$pkgname
MimeType=image/vnd.dwg;image/vnd.dxf;
Categories=Graphics;2DGraphics;3DGraphics;
EOF

  # Handles areskudo:// links, for example from the account login
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$pkgname-url.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=ARES Commander URL Handler
Exec=$pkgname -url %u
Icon=$pkgname
MimeType=x-scheme-handler/areskudo;
NoDisplay=true
EOF

  local s
  for s in 16 32 48 64 128; do
    install -Dm644 "Resources/pixmaps/${s}x$s/program.png" \
      "$pkgdir/usr/share/icons/hicolor/${s}x$s/apps/$pkgname.png"
  done
}
