# Maintainer:
# Contributor: kevku <kevku@gmx.com>

_pkgname="libxsd"
pkgname="$_pkgname"
pkgver=4.2.0
pkgrel=3
pkgdesc='An open-source, cross-platform W3C XML Schema to C++ data binding compiler (runtime library)'
url='https://www.codesynthesis.com/products/xsd'
license=('GPL-2.0-only')
arch=('any')

makedepends=(
  build2 # AUR
)

_pkgsrc="$_pkgname-$pkgver"
_pkgext="tar.gz"
source=("https://www.codesynthesis.com/download/xsd/${pkgver%.*}/$_pkgsrc.$_pkgext")
sha256sums=('55caf0038603883eb39ac4caeaacda23a09cf81cffc8eb55a854b6b06ef2c52e')

build() {
  bpkg create -d build cc \
    config.cxx=g++ \
    config.cc.coptions="${CFLAGS}"
  cd build
  bpkg add "$srcdir/$_pkgsrc" --type dir
  bpkg rep-fetch
  bpkg build libxsd
}

package() {
  cd build
  bpkg install config.install.root="$pkgdir"/usr libxsd
}
