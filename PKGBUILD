# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=netperfmeter
pkgver=3.0.0
pkgrel=1
pkgdesc="Network performance meter for TCP, MPTCP, SCTP, UDP, DCCP and QUIC"
arch=('x86_64' 'aarch64')
url="https://www.nntb.no/~dreibh/netperfmeter/"
license=('GPL-3.0-or-later')
depends=('bash' 'bzip2' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'kmod' 'lksctp-tools' 'xz' 'zlib' 'zstd')
makedepends=('cmake' 'ghostscript' 'graphicsmagick' 'pdf2svg')
optdepends=('ghostscript: embed fonts in PDF files with pdfembedfonts'
            'qpdf: edit PDF metadata with setpdfmetadata'
            'r: plot results, also needs the data.table, dplyr and ggplot2 R packages')
backup=('etc/netperfmeter.conf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/dreibh/netperfmeter/archive/refs/tags/netperfmeter-${pkgver}.tar.gz")
sha256sums=('6094932f00699932005bdbdf05a6c25e2082833b349725a90815fa6f56530933')

build() {
  cmake -B build -S "${pkgname}-${pkgname}-${pkgver}" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_SYSCONFDIR=/etc \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DWITH_STATIC_LIBRARIES=OFF
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build
  install -Dm644 "${pkgname}-${pkgname}-${pkgver}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
