# Maintainer: Victor Nikiforov (kernel_daemon) 

pkgname=brother-hl-b2180dw
pkgver=4.1.1
pkgrel=0
pkgdesc="Brother HL-B2180DW CUPS driver"
arch=('i686' 'x86_64')
url="http://www.brother.com"
license=('custom')
arch=('i686' 'x86_64')
depends=('cups')
depends_x86_64=('lib32-glibc')

source=("https://download.brother.com/welcome/dlf105940/hlb2180dwpdrv-4.1.1-0.i386.rpm")
sha512sums=('0d4322c25710a837e863332f0bfbe79a4f6ba56ae50fa6b3730739eb7876cf89349f184d2e09e752db821f7bc23b4ab3cd41baabaaf767d1d1b27e3757e361cc')

package(){
  cp -R "$srcdir/opt" "$pkgdir/opt"
  ln -s "/opt/brother/Printers/HLB2180DW/lpd/$CARCH/rawtobr3" "$pkgdir/opt/brother/Printers/HLB2180DW/lpd/rawtobr3"
  ln -s "/opt/brother/Printers/HLB2180DW/lpd/$CARCH/brprintconflsr3" "$pkgdir/opt/brother/Printers/HLB2180DW/lpd/brprintconflsr3"

  install -d "$pkgdir/usr/lib/cups/filter/"
  ln -s "/opt/brother/Printers/HLB2180DW/cupswrapper/lpdwrapper" "$pkgdir/usr/lib/cups/filter/brother_lpdwrapper_HLB2180DW"

  install -d "$pkgdir/usr/share/cups/model/"
  ln -s "/opt/brother/Printers/HLB2180DW/cupswrapper/brother-HLB2180DW-cups-en.ppd" "$pkgdir/usr/share/cups/model"

  install -Dm644 "$srcdir/opt/brother/Printers/HLB2180DW/LICENSE_ENG.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE_ENG.txt"
  install -Dm644 "$srcdir/opt/brother/Printers/HLB2180DW/LICENSE_JPN.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE_JPN.txt"
}


