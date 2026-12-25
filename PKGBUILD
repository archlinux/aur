# Maintainer:
# Contributor: kevku <kevku@gmx.com>

_pkgname="xsd"
pkgname="$_pkgname"
pkgver=4.2.0
pkgrel=3
pkgdesc='An open-source, cross-platform W3C XML Schema to C++ data binding compiler'
url='https://www.codesynthesis.com/products/xsd'
license=('GPL-2.0-only')
arch=('x86_64')

depends=(
  libcutl # AUR
  libgcc
  libxsd-frontend # AUR
  xerces-c
)
makedepends=(
  build2 # AUR
)

_pkgsrc="$_pkgname-$pkgver"
_pkgext="tar.gz"
source=("https://www.codesynthesis.com/download/xsd/${pkgver%.*}/$_pkgsrc.$_pkgext")
sha256sums=('2bed17c601cfb984f9a7501fd5c672f4f18eac678f5bdef6016971966add9145')

build() {
  bpkg create -d build cc \
    config.cxx=g++ \
    config.cc.coptions="${CXXFLAGS} ${LDFLAGS}"
  cd build
  bpkg add "$srcdir/$_pkgsrc" --type dir
  bpkg rep-fetch
  bpkg build xsd ?sys:libxerces-c/* ?sys:libxsd-frontend/* ?sys:libcutl/*
}

package() {
  cd build
  bpkg install config.install.root="$pkgdir"/usr xsd

  # Fix conflicts with mono
  mv "$pkgdir"/usr/bin/xsd{,cxx}
  mv "$pkgdir"/usr/share/man/man1/xsd{,cxx}.1

  install -Dm644 "$srcdir/$_pkgsrc/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
