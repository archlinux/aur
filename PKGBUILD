# Based on brother-td4520dn by metoj <baltodom0@gmail.com>.

pkgbase=brother-rjtdtj
pkgname=(
  brother-rjtdtj-common
  brother-rj2035b
  brother-rj2055wb
  brother-rj3035b
  brother-rj3055wb
  brother-td4420tn
  brother-td4520tn
  brother-td4650tnwb
  brother-td4650tnwbr
  brother-td4750tnwb
  brother-td4750tnwbr
  brother-tj4005dn
  brother-tj4010tn
  brother-tj4020tn
  brother-tj4021tn
  brother-tj4021tnr
  brother-tj4120tn
  brother-tj4121tn
  brother-tj4121tnr
  brother-tj4420tn
  brother-tj4422tn
  brother-tj4520tn
  brother-tj4522tn
  brother-tj4620tn
  brother-tj6421tn
  brother-tj6521tn
)
pkgver=1.0.0.21
pkgrel=1
pkgdesc='CUPS drivers for Brother RJ, TD and TJ label printers'
arch=('x86_64')
url='https://support.brother.com/'
license=('LicenseRef-Brother')
depends=('cups' 'libcups' 'glibc' 'libusb')
options=('!strip' '!debug')
source=('https://download.brother.com/welcome/dlfp100747/tgdlpr10021.zip'
        'LICENSE')
sha256sums=('671b6faa52bf5fa89b39804c09635f6d54b581c28557273ed74a3450aa8d2333'
            'cdd1955a9996bc246ba54e84f0a5ccbfdf6623962b668188762389aa79ef9811')

prepare() {
  bsdtar -xf "tgdlpr10021/Brotherbarcodedriver-${pkgver}-${CARCH}.tar.gz"
}

package_brother-rjtdtj-common() {
  pkgdesc='Shared CUPS filter and backends for Brother RJ/TD/TJ printers'
  install=brother-rjtdtj.install

  cd "Brotherbarcodedriver-${pkgver}"
  install -Dm755 rastertobarcodetspl "$pkgdir/usr/lib/cups/filter/rastertobarcodetspl"
  install -Dm755 backend/brusb "$pkgdir/usr/lib/cups/backend/brusb"
  install -Dm755 backend/brsocket "$pkgdir/usr/lib/cups/backend/brsocket"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

_package_printer() {
  local model=$1 ppd=$2

  # Use a unique filename even when several printers share an upstream series PPD.
  install -Dm644 "$srcdir/Brotherbarcodedriver-${pkgver}/ppd/${ppd}.ppd" \
    "$pkgdir/usr/share/cups/model/brother/${model}.ppd"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_brother-rj2035b() {
  pkgdesc='CUPS driver for the Brother RJ-2035B label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer RJ-2035B RJ-2035B
}

package_brother-rj2055wb() {
  pkgdesc='CUPS driver for the Brother RJ-2055WB label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer RJ-2055WB RJ-2055WB
}

package_brother-rj3035b() {
  pkgdesc='CUPS driver for the Brother RJ-3035B label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer RJ-3035B RJ-3035B
}

package_brother-rj3055wb() {
  pkgdesc='CUPS driver for the Brother RJ-3055WB label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer RJ-3055WB RJ-3055WB
}

package_brother-td4420tn() {
  pkgdesc='CUPS driver for the Brother TD-4420TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TD-4420TN TD-4420TN
}

package_brother-td4520tn() {
  pkgdesc='CUPS driver for the Brother TD-4520TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TD-4520TN TD-4520TN
}

package_brother-td4650tnwb() {
  pkgdesc='CUPS driver for the Brother TD-4650TNWB label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TD-4650TNWB TD-4650TNWB
}

package_brother-td4650tnwbr() {
  pkgdesc='CUPS driver for the Brother TD-4650TNWBR label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TD-4650TNWBR TD-4650TNWBR
}

package_brother-td4750tnwb() {
  pkgdesc='CUPS driver for the Brother TD-4750TNWB label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TD-4750TNWB TD-4750TNWB
}

package_brother-td4750tnwbr() {
  pkgdesc='CUPS driver for the Brother TD-4750TNWBR label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TD-4750TNWBR TD-4750TNWBR
}

package_brother-tj4005dn() {
  pkgdesc='CUPS driver for the Brother TJ-4005DN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4005DN TJ-4005DN
}

package_brother-tj4010tn() {
  pkgdesc='CUPS driver for the Brother TJ-4010TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4010TN TJ-4010TN
}

package_brother-tj4020tn() {
  pkgdesc='CUPS driver for the Brother TJ-4020TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4020TN TJ-40
}

package_brother-tj4021tn() {
  pkgdesc='CUPS driver for the Brother TJ-4021TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4021TN TJ-40
}

package_brother-tj4021tnr() {
  pkgdesc='CUPS driver for the Brother TJ-4021TNR label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4021TNR TJ-40
}

package_brother-tj4120tn() {
  pkgdesc='CUPS driver for the Brother TJ-4120TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4120TN TJ-41
}

package_brother-tj4121tn() {
  pkgdesc='CUPS driver for the Brother TJ-4121TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4121TN TJ-41
}

package_brother-tj4121tnr() {
  pkgdesc='CUPS driver for the Brother TJ-4121TNR label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4121TNR TJ-41
}

package_brother-tj4420tn() {
  pkgdesc='CUPS driver for the Brother TJ-4420TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4420TN TJ-44
}

package_brother-tj4422tn() {
  pkgdesc='CUPS driver for the Brother TJ-4422TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4422TN TJ-44
}

package_brother-tj4520tn() {
  pkgdesc='CUPS driver for the Brother TJ-4520TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4520TN TJ-45
}

package_brother-tj4522tn() {
  pkgdesc='CUPS driver for the Brother TJ-4522TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4522TN TJ-45
}

package_brother-tj4620tn() {
  pkgdesc='CUPS driver for the Brother TJ-4620TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-4620TN TJ-46
}

package_brother-tj6421tn() {
  pkgdesc='CUPS driver for the Brother TJ-6421TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-6421TN TJ-64
}

package_brother-tj6521tn() {
  pkgdesc='CUPS driver for the Brother TJ-6521TN label printer'
  depends=("brother-rjtdtj-common=$pkgver-$pkgrel")
  _package_printer TJ-6521TN TJ-65
}
