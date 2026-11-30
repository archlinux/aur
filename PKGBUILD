# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=tvpaint-professional
pkgver=12.1.1
pkgrel=1
pkgdesc="2D bitmap animation software, professional edition"
url="https://www.tvpaint.com/"
arch=(x86_64)
license=(LicenseRef-TVPaint)
depends=(
  at-spi2-core
  cairo
  dbus
  fontconfig
  freetype2
  gdk-pixbuf2
  glib2
  glibc
  gtk3
  harfbuzz
  krb5
  libcanberra
  libgcc
  libglvnd
  libpulse
  libstdc++
  libx11
  libxcb
  libxcursor
  libxext
  libxfixes
  libxi
  libxkbcommon
  libxkbcommon-x11
  libxrandr
  libxrender
  pango
  util-linux-libs
  wibu-codemeter
  xcb-util-image
  xcb-util-keysyms
  xcb-util-renderutil
  xcb-util-wm
  zlib
)
# Wibu protected binaries; do not modify them.
options=(!strip !debug)
_id=22625wo
_app=tvp-animation-${pkgver%%.*}-pro
_dir="TVPaint Animation $pkgver Pro (linux-64-deb wibu)"
# Note: you need to buy TVPaint Animation at $url and place the tar file
# in the current or $SRCDEST directory.
source=("local://$_dir [$_id].tar")
sha256sums=('9d590d8caf6d4729de3fb85fc4e3dbfb6547313b0f8e166d8d79f38679f04001')

package() {
  cd "$_dir"
  bsdtar -xOf "TVPaint Animation $pkgver $_id Pro (64 wibu).deb" data.tar.gz |
    bsdtar -xf - -C "$pkgdir" --no-same-permissions

  # Upstream marks all data files as executable
  find "$pkgdir/usr/share" -path "*/tvpaint-developpement" -prune -o -type f -exec chmod 644 {} +

  # The upstream postinst creates these links
  local d=/usr/share/tvpaint-developpement/$_app
  install -d "$pkgdir/usr/bin"
  ln -s $d/$_app "$pkgdir/usr/bin/$_app"
  ln -s $d/tvp-thumbnailer "$pkgdir/usr/bin/tvp-thumbnailer"
  ln -s $d/tvpconverter-gui "$pkgdir/usr/bin/tvpconverter-desktop"

  install -Dm644 EULA-* -t "$pkgdir/usr/share/licenses/$pkgname"
}
