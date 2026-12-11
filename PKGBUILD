# Maintainer: Igor Kalicinski <igorkalicinski@gmail.com>
# Updated by .github/workflows/release.yml: pkgver and sha256sums are filled in per release.
# depends/makedepends are also what CI installs, so keep them complete.
pkgname=aronnax
pkgver=0.1.1
pkgrel=1
pkgdesc="Nemo fork that doubles as the system file chooser (xdg-desktop-portal FileChooser backend)"
arch=('x86_64')
url="https://github.com/hoxton314/aronnax"
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later')
depends=(
  at-spi2-core
  bash
  cairo
  cinnamon-desktop
  dconf
  exempi
  gdk-pixbuf2
  glib2
  glibc
  gst-plugins-base-libs
  gstreamer
  gtk-layer-shell
  gtk3
  gvfs
  hicolor-icon-theme
  json-glib
  libexif
  libgcc
  libx11
  libxmlb
  pango
  python
  python-cairo
  python-gobject
  wayland
  xapp
  xdg-desktop-portal
)
makedepends=(
  glib2-devel
  gobject-introspection
  intltool
  libgsf
  meson
)
optdepends=(
  'catdoc: search helpers support for legacy MS Word files'
  'cinnamon-translations: i18n'
  'ffmpegthumbnailer: support for video thumbnails'
  'ghostscript: search helpers support for PostScript files'
  'gvfs-smb: browse and pick files on SMB shares'
  'libgsf: search helpers support for MS Office files'
  'libreoffice: search helpers support for legacy MS PowerPoint files'
  'poppler: search helpers support for PDF files'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('d4fbf95f39a04082c7f0aed8963f4c44f66e16b65303edd577b61380df09a59e')

build() {
  arch-meson "${pkgname}-${pkgver}" build -D gtk_layer_shell=true
  meson compile -C build
}

package() {
  meson install -C build --destdir="$pkgdir"
}
