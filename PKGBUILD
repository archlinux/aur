# Maintainer: Dominik Kummer <devel@arkades.org>
pkgname=augeas-git
pkgver=r3181.bebb6a34
pkgrel=2
pkgdesc='A configuration editing tool that parses config files and transforms them into a tree (Git checkout)'
arch=('x86_64')
url='https://augeas.net'
license=('LGPL-2.1-or-later')
depends=('glibc' 'libgcc' 'libxml2' 'readline')
makedepends=('git')
_pkgname=augeas
source=("${_pkgname}::git+https://github.com/hercules-team/augeas.git"
        'gnulib::git+https://https.git.savannah.gnu.org/git/gnulib.git')
sha512sums=('SKIP'
            'SKIP')
provides=('augeas')
conflicts=('augeas')

prepare() {
  cd "${srcdir}/${_pkgname}"
  git submodule init
  git config submodule.gnulib.url "${srcdir}/gnulib"
  git -c protocol.file.allow=always submodule update --init --checkout
}

pkgver() {
  cd "${srcdir}/${_pkgname}"
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "${srcdir}/${_pkgname}"
  ./autogen.sh --prefix=/usr --sysconfdir=/etc --localstatedir=/var
  make
}

check() {
  cd "${srcdir}/${_pkgname}"
  make check
}

package() {
  cd "${srcdir}/${_pkgname}"
  make DESTDIR="${pkgdir}" install
}
