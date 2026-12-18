# Maintainer: Salvatore Cirasa < info at cirasa dot dev >
pkgname=sharp-mx-c55-10-ps
pkgver=1.7
pkgrel=1
pkgdesc="PPD files for Sharp PostScript Printers (BP-40C26 to BP-70C45)"
arch=('i686' 'x86_64')
url="https://global.sharp"
license=('LicenseRef-Sharp')
depends=('cups')
archive="sharp-${pkgver}-mx-c55-10-ps"
source=("https://global.sharp/restricted/print/mfpdl/sites/default/files/Global_Download_Data/11356/${archive}.tar.gz")
sha512sums=('e657df040e3c90b36ef1a1dad9080a430ff171c3bfef746a180bab597846a9af8bcac13f1b15d7ee48d5be12545601899ae54e753c30b504f8ed49697613d87e')

package() {
  cd "$srcdir"
  tar xf "${archive}.tar.gz"
  mkdir -p "$pkgdir/usr/share/cups/model/Sharp"
  mv ${srcdir}/${archive}/*.ppd $pkgdir/usr/share/cups/model/Sharp/
}
