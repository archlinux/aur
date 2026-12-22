# Maintainer: Andreas Baumann <abaumann@yahoo.com>

pkgname=pgfuse
pkgver=0.0.2
pkgrel=5
pkgdesc="FUSE-based file system with a PostgreSQL storage backend"
url="https://www.pgfuse.org"
license=('GPL-3.0-or-later')
arch=('i686' 'x86_64')
depends=('fuse' 'postgresql-libs')
makedepends=('pkg-config')
source=("https://www.andreasbaumann.cc/${pkgname}/${pkgname}-${pkgver}.tar.gz"
        "install-explicit-modes.patch")
md5sums=('19130ec8b1e96f7ce427fa269f316017'
         '58de4834eebf384bae7cce02b98df72b')

prepare() {
	cd ${srcdir}/${pkgname}-${pkgver}

	# the tarball ships pgfuse.1/schema.sql as 0600 and "cp" carries that through
	patch -Np1 < "${srcdir}/install-explicit-modes.patch"
}

build() {
	cd ${srcdir}/${pkgname}-${pkgver}

	make
}

package() {
	cd ${srcdir}/${pkgname}-${pkgver}

	make DESTDIR=$pkgdir install
}
