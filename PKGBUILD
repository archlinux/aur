# Maintainer:  Andrew O'Neill <andrew at haunted dot sh>
# Contributor: Steven Honeyman <stevenhoneyman at gmail com>
# Contributor: Alexej Magura <agm2819*gmail*>
# Contributor: Dragonlord <dragonlord[at]seznam[.]cz>
# Contributor: daniel <quite a hack org>

pkgname=fim
pkgver=0.8.1
pkgrel=1
pkgdesc='A highly customizable and scriptable image viewer.'
arch=('i686' 'x86_64')
url='https://www.nongnu.org/fbi-improved/'
license=('GPL-2.0-or-later')
depends=('jasper' 'libarchive' 'libexif' 'poppler' 'terminus-font')
optdepends=('aalib: ASCII art support'
            'djvulibre: djvu support'
            'giflib: GIF support'
            'graphicsmagick: GraphicsMagick support'
            'gtk3: GTK3 support'
            'imagemagick: use convert for unrecognized files'
            'libavif: avif support'
            'libcaca: colour ASCII art support'
            'libheif: heif/heic support'
            'libjpeg-turbo: JPEG support'
            'libpng: PNG support'
            'libspectre: postscript support'
            'libtiff: TIFF support'
            'libwebp: WebP support'
            'qoi: QOI support'
            'sdl: X support')
source=("http://download.savannah.gnu.org/releases/fbi-improved/${pkgname}-${pkgver}.tar.gz"
        "${pkgname}.patch")
sha256sums=('430606694cc271065b75695f7f7615ae8919052f14dfeb21a6a23f2252810cce'
            '032267341ad5bcf5907a32f8239e52c84ecad1f3ad86b6473deea5cd7c339fe6')

prepare() {
  cd "${pkgname}-${pkgver}"

  patch -p1 -i "${srcdir}/${pkgname}.patch"
}

build() {
  cd "${pkgname}-${pkgver}"

  ./configure CXXFLAGS="-std=gnu++20 -O2" LIBS=-lpthread \
    --prefix=/usr --disable-debug --enable-poppler --enable-jasper --enable-archive \
    --enable-graphicsmagick --enable-hardcoded-font

  make
}

package() {
  cd "${pkgname}-${pkgver}"

  make DESTDIR=${pkgdir} install
}
