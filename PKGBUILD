# Maintainer: Rubin Simons <me@rubin55.org>

pkgname=tvpaint-professional
pkgver=11.7.6
pkgrel=1
pkgdesc="2D bitmap animation software, professional edition"
url="https://www.tvpaint.com/"
arch=(x86_64)
license=(LicenseRef-TVPaint)
depends=(
  cairo
  dbus
  fontconfig
  freetype2
  glib2
  glibc
  gtk3
  krb5
  libcanberra
  libgcc
  libglvnd
  libpulse
  libstdc++
  libx11
  libxcb
  libxext
  libxi
  libxkbcommon
  libxkbcommon-x11
  libxrandr
  util-linux-libs
  wibu-codemeter
  xcb-util
  xcb-util-image
  xcb-util-keysyms
  xcb-util-renderutil
  xcb-util-wm
  zlib
)
optdepends=('xsane: scanner support')
# Wibu protected binaries; do not modify them.
options=(!strip)
_id=22625wo
_app=tvp-animation-$pkgver-pro
_dir="TVPaint Animation $pkgver Pro (linux-64-deb wibu)"
# Note: you need to buy TVPaint Animation at $url and place the tar file
# in the current or $SRCDEST directory.
source=("local://$_dir [$_id].tar")
sha256sums=('ab696a6fb6c271056aada8c188dc92673dd0306fd21da2852efa42c3fa7e850a')

package() {
  cd "$_dir"
  bsdtar -xOf "TVPaint Animation $pkgver $_id Pro (64 wibu).deb" data.tar.gz |
    bsdtar -xf - -C "$pkgdir" --no-same-permissions

  # Upstream marks all data files as executable
  find "$pkgdir/usr/share" -path "*/tvpaint-developpement" -prune -o -type f -exec chmod 644 {} +

  # Match the real window class, so the desktop can find the icon
  sed -i "s/^StartupWMClass=.*/StartupWMClass=tvp-animation-${pkgver%%.*}-pro/" \
    "$pkgdir/usr/share/applications/$_app.desktop"

  # This entry starts the converter server, which has no window
  rm "$pkgdir/usr/share/applications/tvpconverter.desktop"

  # The upstream postinst creates these links
  local f
  install -d "$pkgdir/usr/bin"
  for f in $_app $_app-thumbnailer tvpconverter; do
    ln -s "/usr/share/tvpaint-developpement/$_app/$f" "$pkgdir/usr/bin/$f"
  done

  # The upstream postinst creates this file, the thumbnailer reads it
  install -Dm644 /dev/stdin "$pkgdir/opt/tvpaint-developpement/$_app/host.rc" <<EOF
[$_app]
homedir=/usr/share/tvpaint-developpement/$_app
distribution=kDebian
EOF

  install -Dm644 EULA-* -t "$pkgdir/usr/share/licenses/$pkgname"
}
