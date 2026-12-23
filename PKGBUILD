# Co-Maintainer: Jose Riha <jose1711 gmail com>
# Maintainer: John Lane <archlinux at jelmail dot com>

pkgname=kryoflux
pkgdesc="USB Floppy Controller for Software Preservation"
pkgver=3.5
_build=r4
pkgrel=3
arch=('x86_64' 'aarch64')
url="http://www.kryoflux.com"
license=('custom')
provides=('capsimage')
conflicts=('capsimage')
depends=('glibc' 'libusb')
install=kryoflux.install
makedepends=('gendesk' 'imagemagick')
optdepends=('java-runtime: for the Kryoflux GUI')
source=("https://www.kryoflux.com/download/kryoflux_${pkgver}0_linux_${_build}.tar.gz"
        '80-kryoflux.rules'
        'kryoflux.sh')
sha256sums=('f203caf7cd2f883ad67379d8ed86ad55a18fa8f726bd43fd6f6f38b2ae8aa3a9'
            '97ad62cebf82a811a452ceab896be4669c2c086e87522f95f1941c573f485b8d'
            '439cb2ea75aa8f8f150bb1ae1e7f0085f7e039dc41c448b0b39456f79571d936')

prepare() {
  cd "${srcdir}"
  gendesk -f -n --pkgname "${pkgname}" --pkgdesc "Control program for KryoFlux" --exec "kryoflux" --categories "Utility;Archiving"
  bsdtar -xf "Linux_Release${pkgver}0/dtc/kryoflux-ui.jar" images/logo.png
  magick images/logo.png -background None -gravity center -extent 186x186 kryoflux.png
}

package() {
  pkgroot=${pkgdir}/usr
  #pkgroot=${pkgdir}/usr/local

  cd "$srcdir"
  install -Dm644 80-kryoflux.rules ${pkgdir}/etc/udev/rules.d/80-kryoflux.rules

  cd "$srcdir/Linux_Release${pkgver}0"
  install -d ${pkgroot}/{bin,lib}
  if [ "$CARCH" = "x86_64" ]
  then
    ar -xv dtc/x86_64/kryoflux-dtc_${pkgver}.0_amd64.deb data.tar.gz
  else
    ar -xv dtc/arm64/kryoflux-dtc_${pkgver}.0_arm64.deb data.tar.gz
  fi
  tar -C ${pkgdir} -xvf data.tar.gz
  # rename dtc binary to kdtc to avoid clash with dtc package (suggested by @frankspace)
  mv ${pkgdir}/usr/bin/dtc ${pkgdir}/usr/bin/kdtc
  # we'll also copy dtc under original name to /usr/share/java/kryoflux
  install -Dm755 ${pkgdir}/usr/bin/kdtc ${pkgroot}/share/java/kryoflux/dtc
  install -Dm644 dtc/kryoflux-ui.jar ${pkgroot}/share/java/kryoflux/kryoflux-ui.jar

  # Documents
  install -d ${pkgdir}/usr/share/{licenses,doc}/kryoflux
  install -Dm644 LICENCE.txt ${pkgdir}/usr/share/licenses/kryoflux/LICENCE
  install -m644 docs/* ${pkgdir}/usr/share/doc/kryoflux
  install -m644 dtc/*README* ${pkgdir}/usr/share/doc/kryoflux
  cp -a schematics ${pkgdir}/usr/share/doc/kryoflux

  # Shell wrapper
  install -Dm755 ${srcdir}/kryoflux.sh ${pkgroot}/bin/kryoflux

  # Desktop file
  install -Dm644 "${srcdir}/${pkgname}.desktop" "${pkgroot}/share/applications/${pkgname}.desktop"
  install -Dm644 "${srcdir}/${pkgname}.png" "${pkgroot}/share/pixmaps/${pkgname}.png"
}

# vim: ft=sh syn=sh et
