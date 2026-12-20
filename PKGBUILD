# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=exifprobe
pkgver=2.0.1.r57.geee65ff
pkgrel=1
_commit=eee65ff3c62fed3fff35e690230820bd80c90381
pkgdesc="Probe and report the structure and metadata of digital camera image files"
arch=('x86_64' 'aarch64')
url="https://github.com/hfiguiere/exifprobe"
license=('BSD-2-Clause')
depends=('glibc' 'sh')
source=("${pkgname}-${_commit}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('5cc11a6a8933a6b2e47673c11c60964f2e6ebb4824796cd6d4102b2c5d755be1')

prepare() {
  cd "${pkgname}-${_commit}"
  # makebyteorder.sh reports big-endian with current glibc headers, which breaks all parsing.
  echo '#define NATIVE_BYTEORDER_LITTLE_ENDIAN' > byteorder.h
}

build() {
  cd "${pkgname}-${_commit}"
  make CC="${CC:-cc}"
}

package() {
  cd "${pkgname}-${_commit}"
  make PREFIX="${pkgdir}/usr" install
  install -Dm644 README.md DESCRIPTION MAKER_NOTES -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE.EXIFPROBE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
