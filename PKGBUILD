# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>
# Contributor: Andy Weidenbaum <archbaum@gmail.com>

_name=runawk
pkgname="${_name}"
pkgver=1.7.0
pkgrel=2
pkgdesc="AWK wrapper that provides support for modules"
arch=('i686' 'x86_64')
url="https://github.com/cheusov/${_name}"
license=('MIT')
conflicts=("${_name}-git")
depends=('bash')
makedepends=('git' 'bmake' 'mk-configure')

source=("${_name}::git+${url}.git#tag=${_name}-$pkgver")
sha256sums=('4ab21f6f0361b9f391e0aef7be05ea058ed09ffed3dc94333139137b1505add9')

prepare() {
  cd "$srcdir/${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man
  export SUBPRJ_DFLT='runawk modules examples a_getopt doc'
  
  mkc_compiler_settings
}

build() {
  cd "$srcdir/${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man
  export SUBPRJ_DFLT='runawk modules examples a_getopt doc'

  MAKE=bmake mkcmake all
}

check() {
  cd "$srcdir/${_name}"

  MAKE=bmake mkcmake test
}

package() {
  cd "$srcdir/${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man
  export SUBPRJ_DFLT='runawk modules examples a_getopt doc'
  
  MAKE=bmake mkcmake DESTDIR="$pkgdir" install

  install -Dm644 <(sed -n '2,22p' "${_name}/${_name}.c" | sed 's/^.\*.//; s/^.\*//') "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

