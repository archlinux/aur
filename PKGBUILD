# Maintainer: David Manouchehri <david@davidmanouchehri.com>

pkgname=iverilog-git
_gitname=$(printf ${pkgname%%-git})
_gitauthor=steveicarus
pkgver=s20260301.r1708.geb2f75a2a
pkgrel=1
pkgdesc="Icarus Verilog simulation and synthesis tool"
arch=('i686' 'x86_64')
url="https://github.com/steveicarus/iverilog"
license=('GPL-2.0-or-later')
depends=('bzip2' 'glibc' 'libgcc' 'libstdc++' 'readline' 'sh' 'zlib')
provides=("$_gitname")
conflicts=("$_gitname-snapshot" "$_gitname-legacy" "$_gitname")
options=('staticlibs')
makedepends=('git' 'gperf' 'bison' 'flex')
source=("git+https://github.com/$_gitauthor/$_gitname.git")
sha512sums=('SKIP')

pkgver() {
  cd "$srcdir/$_gitname"
  git describe --long | sed 's/\([^-]*-g\)/r\1/;s/-/./g' 
}

build() {
  cd "$srcdir/$_gitname"
  sh autoconf.sh
  ./configure --prefix=/usr
  make
}

package() {
  cd "$srcdir/$_gitname"
  make prefix="$pkgdir/usr" install
}
