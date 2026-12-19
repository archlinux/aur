# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=libfpx
pkgver=1.3.2.1
pkgrel=1
pkgdesc='FlashPix open source toolkit - a C/C++ library for reading and writing FlashPix images'
arch=('x86_64')
url='https://github.com/ImageMagick/libfpx/'
license=('LicenseRef-Custom')
depends=(
    'glibc'
    'libgcc'
    'libstdc++')
source=("https://github.com/ImageMagick/libfpx/releases/download/${pkgver%.*}-${pkgver##*.}/${pkgname}-${pkgver%.*}-${pkgver##*.}.tar.xz"{,.asc})
sha256sums=('16e49ba6e894e5d429d749a809f37596f52dde44e444ad6d6dcd17549cbcc0bc'
            'SKIP')
validpgpkeys=('D8272EF51DA223E4D05B466989AB63D48277377A')  # Lexie Parsimoniae

prepare() {
    # create a 'LICENSE' file (note: license is in the file 'flashpix.h')
    cp -af "${pkgname}-${pkgver%.*}-${pkgver##*.}"/{flashpix.h,LICENSE}
    
    # erase characters denoting comments
    sed -i '1s/^.\{,3\}//'    "${pkgname}-${pkgver%.*}-${pkgver##*.}/LICENSE"
    sed -i '2,79s/^.\{,2\}//' "${pkgname}-${pkgver%.*}-${pkgver##*.}/LICENSE"
    sed -i '80s/^.\{,3\}//'   "${pkgname}-${pkgver%.*}-${pkgver##*.}/LICENSE"
}

build() {
    cd "${pkgname}-${pkgver%.*}-${pkgver##*.}"
    ./configure \
        --prefix='/usr' \
        --enable-static='no' \
        --enable-shared='yes'
    make
}

check() {
    make -C "${pkgname}-${pkgver%.*}-${pkgver##*.}" check
}

package() {
    make -C "${pkgname}-${pkgver%.*}-${pkgver##*.}" DESTDIR="$pkgdir" install
    install -D -m644 "${pkgname}-${pkgver%.*}-${pkgver##*.}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
