# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Gerardo Exequiel Pozzi <vmlinuz386@yahoo.com.ar>
# Contributor: philomath <philomath868 AT gmail DOT com>
# Contributor: aksr <aksr at t-com dot me>

pkgname=xjobs
pkgdesc="A utility like xargs, but with enhanced support for multiprocessor machines"

pkgver=20261205
pkgrel=1

license=('GPL-2.0')
arch=('x86_64' 'i686')
url="http://www.maier-komor.de/${pkgname}.html"

makedepends=('make' 'gcc')
checkdepends=('gawk' 'bash')
depends=('glibc' 'ncurses' 'bash')

source=("http://www.maier-komor.de/${pkgname}/${pkgname}-${pkgver}.tgz")
md5sums=('2261c1e583fe10fd3d8edebd7d16f0dc')
sha1sums=('0368bed2e84875505611593335686bef3ad6151a')
sha256sums=('2d0789bf634c9f5181488d48b1b9145f85ee67bf8fc02c2c4a69fd7e444f2708')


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
