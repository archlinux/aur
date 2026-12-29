# Maintainer: Peter Mattern <pmattern at arcor dot de>

_pkgname=ttf
pkgname="${_pkgname}"-git
pkgver=1.1.0.r23.ga89584c
pkgrel=2
pkgdesc='A simple C library for using TrueType and OpenType font files'
arch=('x86_64' 'aarch64')
url='https://www.msweet.org/ttf'
license=('Apache-2.0 WITH LLVM-exception')
depends=('glibc')
makedepends=('git')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("git+https://github.com/michaelrsweet/${_pkgname}.git")
sha256sums=('SKIP')

pkgver() {
  cd ${_pkgname}
  git describe --always | sed 's/^v//;s/-/.r/;s/-/./g'
}

build() {
  cd ${_pkgname}
  ./configure --prefix=/usr --disable-static --enable-shared
  make
}

check() {
  cd ${_pkgname}
  make test
}

package() {
  cd ${_pkgname}
  make DESTDIR="${pkgdir}" install
}
