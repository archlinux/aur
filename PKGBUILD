# Maintainer: Danny <12793148@qq.com>

pkgname=mitcad-bin
pkgver=0.79.0
pkgrel=1
pkgdesc='Free, open-source parametric 3D CAD with a design history (AppImage release)'
arch=(x86_64)
url='https://github.com/mitcad/Mitcad'
license=(MIT)
# The AppImage bundles Qt, OCCT, OpenSSL, ICU and the rest; only these stay
# the system's (packaging/linux/make-appimage.sh's exclude list, plus the
# libs every distribution has). libcom_err and libgpg-error are needed by
# the bundled krb5 and gcrypt, libcups by Qt's print support plugin.
depends=(glibc gcc-libs zlib expat freetype2 fontconfig glib2 libglvnd
         libx11 libxcb wayland e2fsprogs libgpg-error hicolor-icon-theme)
optdepends=('libcups: File > Print'
            'mesa: software OpenGL when no vendor driver is available')
provides=(mitcad)
conflicts=(mitcad mitcad-git)
options=(!strip !debug)

# GitHub is slow or unreachable in some networks. The published source keeps
# the official URL; for a local build, download through a mirror instead:
#   _mirror=https://ghfast.top/ makepkg -si
_mirror=${_mirror:-}
source_x86_64=("Mitcad-$pkgver-x86_64.AppImage::${_mirror}https://github.com/mitcad/Mitcad/releases/download/v$pkgver/Mitcad-$pkgver-x86_64.AppImage")
sha256sums_x86_64=('904566f22f24964fbd2dc1f38d6d8d6ded93ebad462b139c4590d6464db689fc')

prepare() {
  cd "$srcdir"
  rm -rf squashfs-root
  chmod +x "Mitcad-$pkgver-x86_64.AppImage"
  # Extracts the AppDir; the runtime needs no FUSE for this.
  ./"Mitcad-$pkgver-x86_64.AppImage" --appimage-extract >/dev/null
}

package() {
  cd "$srcdir/squashfs-root"

  # The whole AppDir, unchanged: usr/bin/mitcad finds its Qt and OCCT through
  # $ORIGIN/../lib, and its translations, textures and fonts in
  # ../share/mitcad. Nothing of it may go into /usr/lib.
  install -d "$pkgdir/opt/mitcad"
  cp -a AppRun usr "$pkgdir/opt/mitcad/"

  # Licences and third-party notices; the rest of usr/share/doc documents the
  # bundled libraries and stays with them in /opt.
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  cp -a usr/share/doc/mitcad/. "$pkgdir/usr/share/licenses/$pkgname/"
  rm -rf "$pkgdir/opt/mitcad/usr/share/doc"

  # Desktop integration.
  install -Dm644 usr/share/applications/mitcad.desktop \
    "$pkgdir/usr/share/applications/mitcad.desktop"
  install -Dm644 usr/share/mime/packages/mitcad.xml \
    "$pkgdir/usr/share/mime/packages/mitcad.xml"
  install -Dm644 usr/share/thumbnailers/mitcad.thumbnailer \
    "$pkgdir/usr/share/thumbnailers/mitcad.thumbnailer"

  local icon
  for icon in usr/share/icons/hicolor/*/apps/mitcad.png; do
    install -Dm644 "$icon" \
      "$pkgdir/usr/share/icons/hicolor/${icon#usr/share/icons/hicolor/}"
  done

  # AppRun keeps the `mitcad cli ...` entry point that the AppImage has.
  install -d "$pkgdir/usr/bin"
  ln -s /opt/mitcad/AppRun "$pkgdir/usr/bin/mitcad"
  ln -s /opt/mitcad/usr/bin/mitcad-cli "$pkgdir/usr/bin/mitcad-cli"
  ln -s /opt/mitcad/usr/bin/mitcad-thumbnailer "$pkgdir/usr/bin/mitcad-thumbnailer"
}

post_install() {
  _update_caches
}

post_upgrade() {
  _update_caches
}

post_remove() {
  _update_caches
}

_update_caches() {
  update-mime-database usr/share/mime || true
  update-desktop-database -q usr/share/applications || true
  gtk-update-icon-cache -q -t -f usr/share/icons/hicolor || true
}
