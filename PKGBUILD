# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pngtools
pkgver=1.4
pkgrel=1
pkgdesc="Tools to inspect, describe and copy PNG images"
arch=('x86_64' 'aarch64')
url="https://github.com/mikalstill/pngtools"
license=('GPL-2.0-only')
depends=('glibc' 'libpng')
makedepends=('docbook-xsl' 'libxslt')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4fdba9b7007a5d5abcef9f260dea65638dcf667b9fbc9b80ee32416314e3cbb9')

prepare() {
  cd "${pkgname}-${pkgver}"
  sed -i 's/ -Werror//' Makefile.am
  # The pages are valid XML once the SGML document type is gone.
  sed -i '/^<!DOCTYPE/d' man/*.sgml.in
  sed -i 's|docbook2man|xsltproc --nonet http://docbook.sourceforge.net/release/xsl/current/manpages/docbook.xsl|' man/Makefile.am
  autoreconf -fi
}

build() {
  cd "${pkgname}-${pkgver}"
  ./configure --prefix=/usr
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" install
  install -Dm644 README.md ABOUT chunks.txt -t "${pkgdir}/usr/share/doc/${pkgname}"
}
