# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Gerardo Exequiel Pozzi <vmlinuz386@yahoo.com.ar>
# Contributor: philomath <philomath868 AT gmail DOT com>
# Contributor: aksr <aksr at t-com dot me>

pkgname=xjobs
pkgdesc="A utility like xargs, but with enhanced support for multiprocessor machines"

pkgver=20261221
pkgrel=1

license=('GPL-2.0')
arch=('x86_64' 'i686')
url="http://www.maier-komor.de/${pkgname}.html"

makedepends=('make' 'gcc')
checkdepends=('gawk' 'bash')
depends=('glibc' 'ncurses' 'bash')

source=("http://www.maier-komor.de/${pkgname}/${pkgname}-${pkgver}.tgz")
md5sums=('fb17598cca7b16056cab71e05d68fb81')
sha1sums=('b62a5acc3510e424bb40a5c6f59378e6ba8eb8d3')
sha256sums=('3669888cb523354f873d313ccb6e92d119db55b475de6b9d1ca382bf48098f46')


build() {
  cd ${srcdir}/${pkgname}-${pkgver}

  ./configure --prefix=/usr

  make
}

check() {
  cd ${srcdir}/${pkgname}-${pkgver}

  ./runtest1.sh
}

package() {
  cd ${srcdir}/${pkgname}-${pkgver}

  make DESTDIR=${pkgdir} install

  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"

  install -Dm644 COPYING -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
