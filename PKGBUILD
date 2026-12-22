# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=mate-applet-nbfc
pkgver=1.0.0
pkgrel=1
pkgdesc="MATE panel applet for NBFC-Linux"
arch=('x86_64')
url="https://github.com/nbfc-linux/mate-applet-nbfc"
makedepends=('meson' 'ninja' 'gcc')
# fix: namcap E: Dependency glibc/glib2/hicolor-icon-theme detected and not
# included -- declare every runtime provider of the libraries the applet links
# against (libc, GLib/GObject, GTK3, GDK-PixBuf, mate-panel-applet) plus the
# hicolor icon theme hierarchy required by the installed icon.
depends=('glibc' 'glib2' 'gtk3' 'gdk-pixbuf2' 'hicolor-icon-theme' 'mate-panel')
license=('GPL-3.0-or-later')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/${pkgname}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('d09c3feffd1d729d4702cf04d60be1e5bf4855b074603c61a09b8151a1fb4e4e')

build() {
  # fix: namcap E: elffile-not-in-allowed-dirs -- namcap's valid_dirs does not
  # include /usr/libexec, so install the applet into /usr/lib/mate-panel/
  # instead: that is the Arch-native applet location (Arch's own mate-panel
  # ships its applets there) and passes namcap's ELF path check. The desktop
  # file and D-Bus service reference the binary through the generated
  # @NBFC_APPLET_LOCATION@ path, so they stay consistent automatically.
  meson setup build --prefix=/usr -Dlibexecdir=lib "${pkgname}-${pkgver}"
  meson compile -C build
}

package() {
  DESTDIR="${pkgdir}" meson install -C build
}

# vim:set ts=2 sw=2 et:
