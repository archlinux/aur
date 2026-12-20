# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hkl
pkgver=5.2.2
pkgrel=1
pkgdesc="Diffractometer computation library and the ghkl interface for crystallography"
arch=('x86_64' 'aarch64')
url="https://repo.or.cz/hkl.git"
license=('GPL-3.0-or-later')
depends=('cairo' 'glib2' 'glibc' 'gsl' 'gtk4')
makedepends=('autoconf-archive' 'git' 'glib2-devel' 'gobject-introspection' 'gtk-doc' 'openssl')
checkdepends=('python-gobject' 'python-matplotlib' 'python-numpy')
optdepends=('python-gobject: use the library from Python')
source=("${pkgname}::git+${url}#tag=v${pkgver}")
sha256sums=('72a5e04352c8db8def0b6283c75030df1d60b785640935e2320457c7e5f560d0')

prepare() {
  cd "${pkgname}"
  mkdir -p m4
  # libhkl2 uses symbols from libhkl-private, so it has to come first when linking the tests
  sed -i -e '/^LDADD = /s|hkl/libhkl-private.la|hkl/api2/libhkl2.la|' \
    -e '/^\t.*hkl\/api2\/libhkl2.la/s|hkl/api2/libhkl2.la|hkl/libhkl-private.la|' tests/Makefile.am
  touch binoculars-ng/modules.mk binoculars-ng/modules.mk.in
  gtkdocize
  autoreconf -fi
}

build() {
  cd "${pkgname}"
  ./configure \
    --prefix=/usr \
    --disable-static \
    --disable-binoculars \
    --disable-hkl-doc \
    --enable-introspection
  make
}

check() {
  make -C "${pkgname}" check
}

package() {
  cd "${pkgname}"
  make DESTDIR="${pkgdir}" install
  install -Dm644 README NEWS -t "${pkgdir}/usr/share/doc/${pkgname}"
}
