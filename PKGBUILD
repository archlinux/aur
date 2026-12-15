# Maintainer: Santiago Burgos <santiago.burgos1089@gmail.com>

pkgname=mint-translations
pkgver=2026.12.14
_commit=b0e7de92883e876e5fd322162a05839f627a9460
pkgrel=1
pkgdesc="Translation files for Linux Mint applications"
arch=('x86_64')
url="https://github.com/linuxmint/$pkgname"
license=('GPL-3.0-or-later')
makedepends=(
    'git'
    'python'
    'python-rich'
)
source=("git+${url}.git#commit=${_commit}")
sha256sums=('6051907a598d58ab918e0a5bead33d4986619fd7e967b9162eb6318509fbc17b')

build() {
  cd "$srcdir/${pkgname}"
  ./1-clean.sh
  make clean
  make 
}

package() {
	cp -rf "${srcdir}/${pkgname}/usr" ${pkgdir}
}
