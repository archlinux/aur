# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>
# Contributor: Andy Weidenbaum <archbaum@gmail.com>

_name=paexec
pkgname="${_name}"
pkgver=1.1.6
pkgrel=1
pkgdesc="Parallel executor, distributes tasks over network or CPUs"
arch=('i686' 'x86_64')
url="https://github.com/cheusov/${_name}"
license=('MIT')
conflicts=("${_name}-git")
depends=('runawk' 'bash' 'glibc' 'libmaa' 'gawk')
makedepends=('git' 'bmake' 'mk-configure' 'clang')

source=("${_name}::git+${url}.git#tag=${_name}-$pkgver")
sha256sums=('SKIP')

prepare() {
  cd "${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man CC=clang
  export SUBPRJ_DFLT='paexec paargs doc examples'

  mkc_compiler_settings
}

build() {
  cd "${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man CC=clang
  export SUBPRJ_DFLT='paexec paargs doc examples'

  CFLAGS+=" -Wno-unused-but-set-global"
  mkcmake all
}

check() {
  cd "${_name}"

  mkcmake test
}

package() {
  cd "${_name}"

  export PREFIX=/usr SYSCONFDIR=/etc MANDIR=/usr/share/man
  export SUBPRJ_DFLT='paexec paargs doc examples'

  mkcmake DESTDIR="$pkgdir" install

  install -Dm644 <(sed -n '45,64p' Makefile | sed 's/^# //; s/^#//') "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

