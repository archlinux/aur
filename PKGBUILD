# Maintainer: grifs <grifoniantaure at gmail dot com>
pkgname=brother-mfc-l8390cdw
pkgver=3.5.2
_rpmrel=0
pkgrel=1
pkgdesc="LPR and CUPS driver for the Brother MFC-L8390CDW"
arch=('i686' 'x86_64')
url="http://solutions.brother.com/linux"
license=('GPL2' 'custom:Brother EULA')
depends_x86_64=('lib32-glibc')
source=("https://download.brother.com/welcome/dlf105782/mfcl8390cdwpdrv-${pkgver}-${_rpmrel}.i386.rpm"
        setupPrintcapij.patch)
sha256sums=('11f4e1ad9c6b2390e4307c3d6ddc605f3c6db23337d7a1ea1e994faa13a7ef83'
            'a8ca9ca7e0282576a05dd3e25b1ebc1b5f7c2b9068a81f9a71d24e1523af41e1')
prepare() {
  cd ${srcdir}/opt/brother/Printers/mfcl8390cdw/inf
  patch < ${srcdir}/setupPrintcapij.patch
}
package() {
  mkdir -p ${pkgdir}/usr/share/cups/model/Brother
  mkdir -p ${pkgdir}/usr/share/ppd/Brother
  mkdir -p ${pkgdir}/usr/lib/cups/filter
  # install -Dm755 ${srcdir}/usr/bin/brprintconf_mfcl8390cdw ${pkgdir}/usr/bin/brprintconf_mfcl8390cdw
  install -Dm755 ${srcdir}/opt/brother/Printers/mfcl8390cdw/lpd/x86_64/brprintconf_mfcl8390cdw ${pkgdir}/usr/bin/brprintconf_mfcl8390cdw
  install -Dm644 ${srcdir}/opt/brother/Printers/mfcl8390cdw/cupswrapper/brother_mfcl8390cdw_printer_en.ppd ${pkgdir}/usr/share/cups/model/Brother
  install -Dm644 ${srcdir}/opt/brother/Printers/mfcl8390cdw/cupswrapper/brother_mfcl8390cdw_printer_en.ppd ${pkgdir}/usr/share/ppd/Brother
  ln -s \
    /opt/brother/Printers/mfcl8390cdw/cupswrapper/brother_lpdwrapper_mfcl8390cdw \
    ${pkgdir}/usr/lib/cups/filter/brother_lpdwrapper_mfcl8390cdw
  cp -r ${srcdir}/opt ${pkgdir}/opt
  ln -s \
    x86_64/brmfcl8390cdwfilter \
    ${pkgdir}/opt/brother/Printers/mfcl8390cdw/lpd/brmfcl8390cdwfilter
  ln -s \
    x86_64/brprintconf_mfcl8390cdw \
    ${pkgdir}/opt/brother/Printers/mfcl8390cdw/lpd/brprintconf_mfcl8390cdw
}
