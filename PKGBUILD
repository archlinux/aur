# Maintainer: Christian Hesse <mail@eworm.de>
# Maintainer: Robin Candau <antiz@archlinux.org>
# Contributor: Maxime Gauduin <alucryd@archlinux.org>
# Contributor: TingPing <tingping@tingping.se>

pkgname=ditrigon
pkgver=1.6.1
pkgrel=1
pkgdesc='A popular and easy to use graphical IRC (chat) client'
arch=('x86_64')
url='https://github.com/bluewww/ditrigon'
license=('GPL-2.0-or-later')
depends=('dbus-glib' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk4'
         'libcanberra' 'openssl' 'pango' 'pciutils')
makedepends=('git' 'glib2-devel' 'intltool' 'iso-codes' 'lua' 'meson' 'perl' 'python-cffi' 'python-setuptools')
optdepends=('enchant: Spell check'
            'iso-codes: Display language names instead of codes'
            'lua: Lua plugin'
            'perl: Perl plugin'
            'python-cffi: Python plugin')
source=("git+https://github.com/bluewww/ditrigon.git#tag=v${pkgver}")
sha256sums=('56803c621f1820e02f21ce766deb3e4208b00d2acf9ee9122c1c1d7c7720c5d6')
options=(!debug)

prepare() {
	cd $srcdir/ditrigon
	sed -i s/1.5.3/$pkgver/ meson.build
	sed -i '/ERR_remove_state (0);/d' src/common/ssl.c
}
build() {
  cd "$srcdir/ditrigon"
  meson setup build \
	-Dprefix=/usr
  meson compile -C build
}

package() {
  cd $srcdir/ditrigon
  DESTDIR="${pkgdir}" meson install -C build

}
