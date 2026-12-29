# Maintainer: AndyHazz <andy.nmc@gmail.com>
pkgname=libfprint-goodix53x5
pkgver=1.94.100
pkgrel=1
pkgdesc="libfprint with Goodix HTK32 (27c6:5335/5385/5395) driver - Dell XPS 13 9305/7390, XPS 15 7590/9570/9575"
arch=('x86_64')
url="https://github.com/AndyHazz/goodix53x5-libfprint"
license=('LGPL-2.1-or-later')
depends=('libusb' 'libgusb' 'libgudev' 'pixman' 'cairo' 'glib2' 'nss'
         'libjpeg-turbo' 'openssl' 'opencv')
makedepends=('git' 'meson' 'ninja' 'gcc' 'pkgconf' 'glib2-devel' 'gtk-doc'
             'gobject-introspection')
optdepends=('fprintd: fingerprint authentication daemon')
provides=('libfprint' 'libfprint-2' 'libfprint-2.so')
conflicts=('libfprint' 'libfprint-2')
options=(!debug)
install="$pkgname.install"
source=("git+https://gitlab.freedesktop.org/libfprint/libfprint.git#tag=v${pkgver}"
        "git+https://github.com/AndyHazz/goodix53x5-libfprint.git#commit=99c33abcae79fed2126ecf101704577c61655b91")
sha256sums=('SKIP'
            'SKIP')

prepare() {
  cd "$srcdir/libfprint"

  # Copy driver sources into the libfprint tree
  cp -r "$srcdir/goodix53x5-libfprint/drivers/goodix53x5" libfprint/drivers/
  cp -r "$srcdir/goodix53x5-libfprint/sigfm" libfprint/

  # Patch meson build files to register the driver and SIGFM library
  patch -p1 < "$srcdir/goodix53x5-libfprint/meson-integration-1.94.100.patch"

  # 1.94.100 does not configure with -Dintrospection=false (fixed upstream since)
  sed -i 's/^\( *\)foreach driver_test: drivers_tests$/\1foreach driver_test, _: drivers_tests/' tests/meson.build
}

build() {
  cd "$srcdir/libfprint"
  # introspection is disabled: with OpenCV 5, g-ir-scanner links libfprint-2
  # against the full OpenCV module set (opencv_viz/opencv_hdf ...), which pull
  # unmet VTK/HDF5 deps and break the introspection link. The driver does not
  # need the typelib, so skip it.
  meson setup builddir --prefix=/usr -Dinstalled-tests=false -Ddoc=false -Dintrospection=false
  ninja -C builddir
}

package() {
  cd "$srcdir/libfprint"
  DESTDIR="$pkgdir" ninja -C builddir install

  # The driver now detaches the cdc_acm kernel driver itself when claiming the
  # USB interface, so the old 91-goodix-fingerprint.rules unbind hack is no
  # longer needed or shipped.
}
