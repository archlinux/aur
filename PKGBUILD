# Maintainer: Eric DeStefano <eric at ericdestefano dot com>
# Contributor: Chris Simpson <csimpson.aur at gmail dot com>
# Contributor: Carlos Sánchez <cargabsj175 at gmail dot com>

pkgname=jzintv
pkgver=20200712
pkgrel=1
pkgdesc="Intellivision Emulator and SDK"
arch=('x86_64')
url="http://spatula-city.org/~im14u2c/intv/"
license=('GPL')
depends=('gcc-libs' 'sdl' 'unix2dos')
provides=('jzintv')
source=(http://spatula-city.org/~im14u2c/intv/dl/jzintv-${pkgver}-src.zip
        jzintv-20200712-termios.patch)
sha512sums=('c7f30018fc5324c48b156b654b9e56b12614f8eb7c67c5a52146241ff985d972fb9d330aafde701e572d355c945e2b9c07145058e7d9e500bf2380b8a78a4ba7'
            'df928727eb718a19f53a1d2b33bfec6fbfa611ba947e2b676727c5dcb024658c49c2dafae6069a98534715a58011339550dd4c96f310394b5832ee81a144a25a')
            
JZBINS="as1600 bin2luigi bin2rom crc32 dasm0256 dasm1600 dis1600 frombit frombit_r fromhex gms2rom imvtogif imvtoppm intvname jzintv luigi2bin rom2bin rom2luigi rom_merge rom_metadata show_grom split_rom tobit tobit_f tobit_r tohex"  

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}-src/src"
  dos2unix plat/plat_lib.c
  patch -Np2 -i "${srcdir}/jzintv-${pkgver}-termios.patch"
  find . -type f -name "Makefile*" -exec sed -i 's/-ltermcap/-lncurses/g' {} +
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}-src/src"
  for bin in $(echo $JZBINS); do
    make -f Makefile ../bin/$bin;
  done
}

package() {
  for bin in $(echo $JZBINS); do
    install -D ${srcdir}/${pkgname}-${pkgver}-src/bin/$bin -t ${pkgdir}/usr/bin/;
  done
  install -d ${pkgdir}/usr/bin ${pkgdir}/usr/share/${pkgname}/{examples,rom} ${pkgdir}/usr/share/doc/${pkgname}
  install -D ${srcdir}/${pkgname}-${pkgver}-src/examples/*.txt -t ${pkgdir}/usr/share/jzintv/examples/
  install -D ${srcdir}/${pkgname}-${pkgver}-src/rom/* -t ${pkgdir}/usr/share/jzintv/rom/
  install -Dm644 ${srcdir}/${pkgname}-${pkgver}-src/COPYING.txt "${pkgdir}/usr/share/licenses/$pkgname/LICENSE"
  cp -Ra ${srcdir}/${pkgname}-${pkgver}-src/doc/* ${pkgdir}/usr/share/doc/${pkgname}/
}
