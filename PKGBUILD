# Maintainer: Frank Siegert <frank.siegert@googlemail.com>
pkgname=cernlib
pkgver=2026.11.01.1
pkgrel=1
pkgdesc="A large collection of CERN libraries and tools for high energy physics, e.g. PAW and GEANT 3.21."
arch=('x86_64' 'i686')
url="https://cernlib.web.cern.ch/index.html"
license=('GPL3')
depends=('cmake' 'make' 'openssl' 'lapack' 'blas' 'gcc' 'libnsl' 'gcc-fortran' 'openmotif' 'git' 'freetype2' 'gawk' 'libxau' 'libxaw' 'freetype2' 'bc' 'findutils' 'xbae')
optdepends=()
source=("https://cernlib.web.cern.ch/download/2026_source/tar/cernlib-cernlib-${pkgver}-free.tar.gz"
        )
noextract=()
sha256sums=('093bd11997590ddb18af9e681bce4c319dcea0c79f2fa73d6a7b306edcf496d0')

build() {
        cd "$srcdir/cernlib-cernlib-${pkgver}-free"
        mkdir -p build
        cd build
        cmake -S ../ -B ./ -DCMAKE_INSTALL_PREFIX=/usr
        cmake --build ./
}

package() {
        cd "$srcdir/cernlib-cernlib-${pkgver}-free"
        cd build
        DESTDIR="$pkgdir/" cmake --install . --prefix=/usr
        ## TODO: conflicts with ROOT
        mv $pkgdir/usr/include/cfortran.h $pkgdir/usr/include/cfortran-cernlib.h
}
