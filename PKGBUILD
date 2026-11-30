# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=ares-commander
pkgver=2019.4.1.5003
pkgrel=1
pkgdesc="DWG compatible 2D and 3D CAD software"
url="https://www.graebert.com/cad-software/ares-commander/"
arch=(x86_64)
license=(LicenseRef-Graebert)
depends=(
  dbus
  fontconfig
  freetype2
  glib2
  glibc
  gst-plugins-base-libs
  gstreamer
  harfbuzz
  libcups
  libgcc
  libglvnd
  libice
  libpulse
  libsm
  libstdc++
  libx11
  libxcb
  libxcomposite
  libxi
  libxkbcommon
  libxkbcommon-x11
  libxml2-legacy
  libxrender
  libxslt
  pcre
  sqlite
  util-linux-libs
  zlib
)
# Prebuilt binaries; do not strip them or make a debug package.
options=(!strip !debug)
_year=${pkgver%%.*}
_app="ARES Commander $_year"
# Note: you need to buy ARES Commander at $url and place the tbz2 file
# in the current or $SRCDEST directory.
source=("local://ARES_Commander_${_year}_SP4-$pkgver-64.tbz2")
sha256sums=('621a5ec5d4dfbfddf2d887bcd7fbe7c9f3f096bdf077af9adff6f1cb9efd8669')

package() {
  cd "$_app-$pkgver-64/opt/graebert-gmbh/$_app"
  install -d "$pkgdir/opt/$pkgname"
  cp -a --no-preserve=ownership . "$pkgdir/opt/$pkgname"

  # TD_PdfExport.tx links the Debian file name of libpcre
  ln -s /usr/lib/libpcre.so.1 "$pkgdir/opt/$pkgname/Libraries/libpcre.so.3"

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

  local s
  for s in 16 32 48 64 128; do
    install -Dm644 "Resources/pixmaps/${s}x$s/program.png" \
      "$pkgdir/usr/share/icons/hicolor/${s}x$s/apps/$pkgname.png"
  done
}
