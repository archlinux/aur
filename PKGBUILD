# Maintainer: Salvatore Cirasa < info at cirasa dot dev >
pkgname=sharp-mx-c55-9-ps
pkgver=1.7
pkgrel=2
pkgdesc="PPD files for Sharp PostScript Printers (BP-40C26 to BP-70C45)"
arch=('i686' 'x86_64')
url="https://global.sharp"
license=('LicenseRef-Sharp')
depends=('cups')
archive="sharp-${pkgver}-mx-c55-9-ps"
source=("https://global.sharp/restricted/print/mfpdl/sites/default/files/Global_Download_Data/11355/${archive}.tar.gz")
sha512sums=('af263f7736c51113aaae927a9a27949159cb335ec8b4e5324cdee393b8c507afa315f4f4cb35ff1e8f05e089912a3f032195f65faf3e9a7517dd204379a3e288')

package() {
  cd "$srcdir"
  tar xf "${archive}.tar.gz"
  mkdir -p "$pkgdir/usr/share/cups/model/Sharp"
  mv ${srcdir}/${archive}/*.ppd $pkgdir/usr/share/cups/model/Sharp/
}
