# Maintainer: Niklas Voigt <niklasvoigt1997@gmail.com>
pkgname=oki-mb491-mb471-mb451
pkgver=1.1
pkgrel=1
_zip=MB491_MB471_MB451_Linux_110_31267
pkgdesc="CUPS PostScript PPD files for the OKI MB451, MB471, MB491 and MB491+LP"
arch=('any')
url="https://www.oki.com/uk/printing/support/drivers-and-utilities/"
license=('GPL-2.0-or-later')
depends=('cups' 'cups-filters')
optdepends=('okimfpsdrv: scanner driver for these multifunction printers')
source=("https://www.oki.com/uk/printing/download/${_zip}.zip")
sha256sums=('99fb9e840582b87b1d89431c1efd79a5e861882fee8c19e568978407f8a43ec1')

package() {
  cd "${_zip%_*}"
  # MB451, MB471, MB491 and MB491+LP (Legal flatbed)
  install -Dm644 -t "$pkgdir/usr/share/ppd/$pkgname" OKM451_a110.ppd.gz OKM471_a110.ppd.gz OKM491_a110.ppd.gz OKM491La110.ppd.gz
}
