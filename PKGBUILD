# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Dominic Radermacher <blip@mockmoon-cybernetics.ch>

pkgname=pslib
pkgver=0.4.8
pkgrel=2
pkgdesc="A C language library to create PostScript files on the fly"
arch=('x86_64' 'aarch64' 'armv7h')
url="http://pslib.sourceforge.net/"
license=('GPL-2.0-or-later')
depends=('glibc' 'libjpeg-turbo' 'libpng' 'libtiff' 'perl' 'perl-xml-parser' 'intltool' 'giflib')

source=(https://downloads.sourceforge.net/project/${pkgname}/${pkgname}/${pkgver}/${pkgname}-${pkgver}.tar.gz)
sha256sums=('81a58dbc12ee514cb4a3e1d608ec86e8a9b3c43ad8098e8f57759b03f8e31fae')

build() {
	cd ${srcdir}/${pkgname}-${pkgver}
    CFLAGS+=' -Wno-unused-result'

	./configure --prefix=/usr
	make
}

package() {
	cd ${srcdir}/${pkgname}-${pkgver}
	make DESTDIR=${pkgdir} install
}

