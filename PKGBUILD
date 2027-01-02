# Maintainer: Aaron Fischer <mail@aaron-fischer.net>
# Contributor: J. W. Birdsong <jwbirdsong AT gmail DOT com>
# Contributor: Kevin Piche <kevin@archlinux.org>
# Contributor: Frank Carlyle McLaughlin <frank@frankspace.com>

pkgname=worker
pkgver=6.1.0
pkgrel=2
pkgdesc="A file manager for the X Window System"
arch=('i686' 'x86_64')
license=('GPL')
url="http://www.boomerangsworld.de/worker"
depends=('avfs' 'dbus' 'file' 'gcc-libs' 'imlib2' 'libx11' 'libxft' 'libxinerama' 'lua' 'openssl' 'xorgproto')
optdepends=('python: find files by checksum script')
makedepends=('libxt')
source=(http://www.boomerangsworld.de/cms/${pkgname}/downloads/${pkgname}-${pkgver}.tar.bz2
        http://www.boomerangsworld.de/cms/${pkgname}/downloads/${pkgname}-${pkgver}.tar.bz2.asc)
sha512sums=('482c735e4eea3fce4e6772209a492b6c07ab5e2ded96489a8937c85bc2f453c360ee75bfa9ba4402ceebcc95834ee5c540a441c6c77e0a16ad86f62896d578f8'
		    'bf3705d51a2df9879b7ae20185c05628e43cb9b58add30d17fcbf28214221a64666ff997c59c786fa27ca9648faaaae13e04e42d8b9b085776e0f3b63bf3e83b')

validpgpkeys=('F9299EE90A729029E71AF26B667132D0FBC52B37') # Ralf Hoffmann

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  ./configure --enable-xft --prefix=/usr
  make
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
}

