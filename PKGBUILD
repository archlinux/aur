# Maintainer:

: ${_xsdver=4.2}

_pkgname="libxsd-frontend"
pkgname="$_pkgname"
pkgver=2.1.0
pkgrel=4
pkgdesc='A compiler frontend for the W3C XML Schema definition language'
url='https://www.codesynthesis.com/projects/libxsd-frontend/'
license=('MIT')
arch=('x86_64')

depends=(
  libcutl # AUR
  libgcc
  xerces-c
)
makedepends=(
  build2 # AUR
)

_pkgsrc="$_pkgname-$pkgver"
_pkgext="tar.gz"
source=("$_pkgsrc.$_pkgext"::"https://www.codesynthesis.com/download/xsd/${_xsdver:?}/$_pkgsrc.$_pkgext")
sha256sums=('98321b9c2307d7c4e1eba49da6a522ffa81bdf61f7e3605e469aa85bfcab90b1')

build() {
  bpkg create -d build cc \
    config.cxx=g++ \
    config.cc.coptions="${CXXFLAGS} ${LDFLAGS}"
  cd build
  bpkg add "$srcdir/$_pkgsrc" --type dir
  bpkg rep-fetch
  bpkg build libxsd-frontend ?sys:libxerces-c/* ?sys:libcutl/*
}

package() {
  cd build
  bpkg install config.install.root="$pkgdir"/usr libxsd-frontend
  rm "$pkgdir"/usr/lib/pkgconfig/libxsd-frontend.static.pc

  install -Dm644 "$srcdir/$_pkgsrc/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
