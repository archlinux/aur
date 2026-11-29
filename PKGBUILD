# Contributor: G_Syme <demichan(at)mail(dot)upb(dot)de>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>
# Maintainer:  Thorsten Töpper <atsutane-aur@freethoughts.de>
# Contributor: ParaSait <parasait at proton dot me>

pkgname=mathomatic
pkgver=16.0.5
pkgrel=10
pkgdesc='General purpose Computer Algebra System written in C'
arch=('x86_64')
license=('LGPL-2.1-or-later')
url="http://mathomatic.orgserve.de/math/"
depends=('readline')
makedepends=('python')
checkdepends=('time')
optdepends=('python: for running /usr/share/doc/mathomatic/factorial/factorial'
            'bash: for running a test script'
            'm4: for complex operations using the matho script'
            'rlwrap: for readline editing'
            'gnuplot: for plotting')
# The original author is dead and the projects site no longer exists. Uploaded a backup copy.
source=('https://github.com/Atsutane/mathomatic/raw/master/mathomatic-16.0.5.tar.bz2'
        '0001-Make-compatible-with-gcc-15-and-Python-3.patch')
sha256sums=('976e6fed1014586bcd584e417c074fa86e4ca6a0fcc2950254da2efde99084ca'
            '4354c7dd9010a4556f9a3bf3f46a90bc0679b886bb9d45c57ef050b294542349')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  patch -p 1 < "${srcdir}/0001-Make-compatible-with-gcc-15-and-Python-3.patch"
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make READLINE=1
  cd primes
  make
}

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make test
  cd primes
  make test
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}/" prefix=/usr m4install

  cd primes
  make DESTDIR="${pkgdir}/" prefix=/usr install
}

# vim:set ts=2 sw=2 et:
