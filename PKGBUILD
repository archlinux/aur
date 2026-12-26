# Maintainer: Igor Kalicinski <igorkalicinski@gmail.com>
# Updated by .github/workflows/release.yml: pkgver and sha256sums are filled in per release.
# depends/makedepends are also what CI installs, so keep them complete.
pkgname=aronnax
pkgver=0.2.1
pkgrel=1
pkgdesc="Nemo fork that doubles as the system file chooser (xdg-desktop-portal FileChooser backend)"
arch=('x86_64')
url="https://github.com/hoxton314/aronnax"
license=('GPL-2.0-or-later AND LGPL-2.0-or-later AND LGPL-2.1-or-later')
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
  libgsf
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
  meson
)
optdepends=(
  'catdoc: search helpers support for legacy MS Word files'
  'cinnamon-translations: i18n'
  'ffmpegthumbnailer: support for video thumbnails'
  'ghostscript: search helpers support for PostScript files'
  'gnome-disk-utility: "Mount archive" action'
  'gvfs-smb: browse and pick files on SMB shares'
  'libreoffice: search helpers support for legacy MS PowerPoint files'
  'poppler: search helpers support for PDF files'
  'python-html2text: search helpers support for EPUB files, with unzip'
  'python-xlrd: search helpers support for legacy MS Excel files'
  'unzip: search helpers support for EPUB files, with python-html2text'
  'xdg-utils: open the actions folder from the layout editor'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('6ff83d7c025e63dd53209acf3eef63bd4ee0ce2a20fb1c7e2fa5f7f439b28634')

build() {
  arch-meson "${pkgname}-${pkgver}" build -D gtk_layer_shell=true
  meson compile -C build
}

package() {
  meson install -C build --destdir="$pkgdir"
}
