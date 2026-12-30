# Maintainer: Guoyi Zhang <guoyizhang at malacology dot net>
# Contributor: Matheus <matheusgwdl@protonmail.com>
pkgname=usearch
_pkgname=usearch12
pkgver=12.0_beta1
_pkgver=${pkgver//_/-}
pkgrel=4
pkgdesc="Open-source usearch"
arch=('x86_64')
url="https://github.com/rcedgar/usearch12"
license=('GPL-3.0-or-later')
# The upstream Makefile links the executable statically.
depends=()
makedepends=('gcc' 'make' 'ccache')
source=(${url}/archive/refs/tags/v${_pkgver}.tar.gz
	"gcc15.patch::https://github.com/rcedgar/usearch12/compare/master...starsareintherose:usearch12:master.patch")
sha256sums=('dbb06e4733801dab1c405616880261bd885ab171dfdb1d44e8ede48d739cdc43'
            'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')

prepare() {
  cd "$_pkgname-$_pkgver"
  patch -p1 -i ../gcc15.patch
}

build() {
  cd "$_pkgname-$_pkgver"
  cd src
  # Bundled zlib uses pre-C23 function declarations.
  make CC="ccache gcc -std=gnu17"
}


package(){
  cd "$_pkgname-$_pkgver"
  install -Dm755 bin/$_pkgname $pkgdir/usr/bin/$pkgname
}
