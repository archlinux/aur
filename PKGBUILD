# Maintainer: Dory <dory@dory.moe>

pkgname=ppd-dell-e525w
pkgver=1.0_28
pkgrel=3
pkgdesc="Dell Color Multifunction Printer E525w Linux PPD Driver"
arch=('any')
url="https://www.dell.com/support/home/en-us/drivers/driversdetails?driverid=074w2"
license=('LicenseRef-Dell')
depends=('cups')
source=('https://downloads.dell.com/FOLDER03001259M/1/Printer_E525w_Driver_Dell_A00_Linux.zip')
sha256sums=('de9c04666e3d7a71e230d928b8e4314cc09dffc1f1cba5b8524bffb339d40015')

prepare() {
  cd "$srcdir"
  bsdtar -xf "dell-color-mfp-e525w_${pkgver//_/-}_all.deb"
  bsdtar -xf data.tar.*
}

package() {
  install -Dm644 \
    "$srcdir/usr/share/cups/model/Dell/Dell_Color_MFP_E525w.ppd.gz" \
    "$pkgdir/usr/share/cups/model/Dell_Color_MFP_E525w.ppd.gz"
  install -Dm644 \
    "$srcdir/usr/share/doc/dell-color-mfp-e525w/copyright" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
