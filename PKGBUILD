# Maintainer: Mantas Mikulėnas <grawity@gmail.com>
pkgbase=autodesk-nlm
pkgname=(autodesk-nlm autodesk-lmgrd)
pkgver=11.19.9.0
pkgrel=2
pkgdesc="FLEXnet License Manager (lmgrd) + Autodesk® vendor daemon (adskflex)"
arch=(x86_64)
url="https://knowledge.autodesk.com/customer-service/network-license-administration"
license=(custom:'¯\_(ツ)_/¯')
source=("https://damassets.autodesk.net/content/dam/autodesk/www/files/linux/nlm${pkgver}_ipv4_ipv6_linux64.tar.gz"
        "lmgrd.service")
md5sums=('50f2357e201b530f0d9daf8c6af903d8'
         '72981b4a0664de79fd1912432feca95f')
sha256sums=('5cd50f617f4befebf1b4dab0a5c6f82d3dfd030a003cbc0d9521153031cb16c6'
            'd73ea2827e5de6f7968c8a6e9362f58faf162e92176b44217529d6208fa9cd5e')

prepare() {
  bsdtar xvf "nlm${pkgver}_ipv4_ipv6_linux64.rpm"
  chmod a-x opt/flexnetserver/LicenseAdministration.pdf
  chmod a-x opt/flexnetserver/adskflex.sig
}

package_autodesk-nlm() {
  pkgdesc="Autodesk® vendor daemon (adskflex) for FLEXnet License Manager"
  depends=("glibc")
  optdepends=("autodesk-lmgrd: FLEXnet License Manager core (lmgrd) distributed by Autodesk"
              "flexnet: FLEXnet License Manager core (lmgrd) distributed by Arm"
              "lmgrd: FLEXnet License Manager core (lmgrd) distributed by MATLAB")

  mkdir -p "$pkgdir"/usr/lib/flexnetserver
  cp -a opt/flexnetserver/adskflex     "$pkgdir"/usr/lib/flexnetserver/adskflex
  cp -a opt/flexnetserver/adskflex.sig "$pkgdir"/usr/lib/flexnetserver/adskflex.sig
}

package_autodesk-lmgrd() {
  pkgdesc="FLEXnet License Manager (lmgrd) distributed by Autodesk"
  provides=("flexnet=$pkgver" "lmgrd=$pkgver") # well, not for ARM...
  conflicts=("flexnet" "lmgrd")
  depends=("glibc" "libgcc")
  optdepends=("autodesk-nlm: Autodesk licensing vendor daemon (adskflex)")

  mkdir -p "$pkgdir"/usr/lib
  cp -a opt/flexnetserver "$pkgdir"/usr/lib/flexnetserver
  rm -f "$pkgdir"/usr/lib/flexnetserver/adskflex
  rm -f "$pkgdir"/usr/lib/flexnetserver/adskflex.sig

  mkdir -p "$pkgdir"/usr/bin
  ln -s ../lib/flexnetserver/lmutil "$pkgdir"/usr/bin/lmutil
  utils=(lmborrow lmborrowl lmdiag lmdown lmhostid lminstall lmlicvalidator
         lmnewlog lmpath lmremove lmreread lmswitch lmswitchr lmstat lmtpminfo
         lmver lmvminfo)
  for bin in ${utils[@]}; do
    ln -s lmutil "$pkgdir"/usr/bin/$bin
  done

  mkdir -p "$pkgdir"/usr/lib/systemd/system
  install -m 644 lmgrd.service "$pkgdir"/usr/lib/systemd/system/lmgrd.service
}

# vim: ts=2:sw=2:et:
