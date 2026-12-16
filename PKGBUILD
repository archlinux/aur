# Maintainer: Carey Metcalfe <carey@[first initial + last name].ca>

pkgname=audiowaveform
pkgver=1.11.1
pkgrel=1
pkgdesc="Generate waveform data and render waveform images from audio files"
arch=('i686' 'x86_64')
url="https://codeberg.org/chrisn/audiowaveform"
license=('GPL-3.0-only')
depends=('libmad' 'libsndfile' 'libid3tag' 'gd' 'boost-libs' 'glibc' 'libstdc++' 'libgcc')
makedepends=('git' 'cmake' 'boost')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::https://codeberg.org/chrisn/audiowaveform/archive/$pkgver.tar.gz")
sha256sums=('cf827d835efe4edb48c16f48be7a9502d7572c9d6f92f811af5238d64b36bda2')

build() {
    cd "$pkgname"
    cmake \
        -B build \
        -S . \
        -DENABLE_TESTS=0 \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_C_FLAGS="$CFLAGS" \
        -DCMAKE_CXX_FLAGS="$CXXFLAGS" \
        -DCMAKE_EXE_LINKER_FLAGS="$LDFLAGS"
    cd build
    make
}

package() {
    cd "$pkgname/build"
    DESTDIR="$pkgdir" make install
}
