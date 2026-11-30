# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=ares-commander
pkgver=2027.2.1.3142
pkgrel=1
pkgdesc="DWG compatible 2D and 3D CAD software"
url="https://www.graebert.com/cad-software/ares-commander/"
arch=(x86_64)
license=(LicenseRef-Graebert)
depends=(
  alsa-lib
  brotli
  dbus
  expat
  fontconfig
  freetype2
  glib2
  glibc
  harfbuzz
  hicolor-icon-theme
  jbigkit
  libcups
  libevent
  libgcc
  libglvnd
  libice
  libjpeg-turbo
  libpulse
  libsm
  libstdc++
  libx11
  libxcb
  libxkbcommon
  libxkbcommon-x11
  nspr
  nss
  openssl
  opus
  pcre2
  xcb-util-cursor
  xcb-util-image
  xcb-util-keysyms
  xcb-util-renderutil
  xcb-util-wm
  zlib
  zstd
)
optdepends=('dotnet-runtime>=8.0: .NET add-ins')
# Prebuilt binaries; do not strip them or make a debug package.
options=(!strip !debug)
_year=${pkgver%%.*}
_app="ARES Commander $_year"
_src=ARES-Commander-$_year-${pkgver#20}-x86_64
source=("https://files.graebert.com/ares/${pkgver#20}/$_src.tar.zst")
sha256sums=('83b4dd4bcad77bcfdf26e24b2cbbcb269d84e7e022303a3745a2f8516c6701b8')

package() {
  cd "$_src/opt/graebert-gmbh/$_app"
  install -d "$pkgdir/opt/$pkgname"
  cp -a --no-preserve=ownership . "$pkgdir/opt/$pkgname"

  # The included libtiff links the Debian file name of libjbig
  ln -s /usr/lib/libjbig.so.2.2 "$pkgdir/opt/$pkgname/Libraries/libjbig.so.0"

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
# The bundled Qt has only the xcb platform plugin
export QT_QPA_PLATFORM=xcb
# Let the .NET 8 code run on a newer .NET runtime
export DOTNET_ROLL_FORWARD=Major
cd "/opt/$pkgname/Linux" && exec ./ARESC "\$@"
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
StartupWMClass=ares-commander-$_year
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
