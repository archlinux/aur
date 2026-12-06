# Maintainer: Franck Duriez <franck@duriez.info>

_pkgbase=aic8800
pkgname=aic8800-dkms
pkgver=6.4.3.0
pkgrel=1

pkgdesc="Kernel modules for BrosTrend AX300 WiFi 6"
arch=('any')
url="https://linux.brostrend.com/troubleshooting/source-code/"
license=('GPL-2.0-only')
depends=('udev' 'dkms')
makedepends=('dos2unix')
conflicts=("${_pkgbase}")
source=(
  "https://linux.brostrend.com/${_pkgbase}-dkms.deb"
  '0001-Fix-DKMS-config.patch'
  '0002-Fix-kernel-logs.patch'
)
sha512sums=('7d9ec4196a992a53a999fdf7b0a181a8127ee28dd07877fe8bacfad5073116a909a5a273c14b9ff8d444a2172db9e89b6ffb1a095b00f6a05e814294c3def354'
            '6c2cb275bce86a605b0a092625416fcc71ba0593f10d4552af83a65d6fbd5b0766455170fd30272456e60618f7cc799716d6516219a391f28cea177f9e511b22'
            '3a3263cb1f30f096408bac8ea27c56bc2afd3241229b1e3bd2b8af3552ad3474edd52570f63e6eb60e33268975abf711850006826634e0efc24234dbc8dc3f47')

prepare() {
  cd "${srcdir}"
  tar xvzf "data.tar.gz"
  cd "usr/src/${_pkgbase}-${pkgver}"
  dos2unix */*.{c,h}
  patch -Np1 -i ../../../0001-Fix-DKMS-config.patch -d .
  patch -Np1 -i ../../../0002-Fix-kernel-logs.patch -d .
}

package() {
  # Copy udev rules
  install -dm 755 "${pkgdir}/usr/lib/udev/rules.d"
  install -m 644 "${srcdir}/lib/udev/rules.d/aic.rules" "${pkgdir}/usr/lib/udev/rules.d/99-aic-modeswitch.rules"

  # Copy device firmware
  install -dm 755 "${pkgdir}/usr/lib/firmware"
  cp -dr --no-preserve=ownership "${srcdir}/lib/firmware/${_pkgbase}DC" "${pkgdir}/usr/lib/firmware"
  cp -dr --no-preserve=ownership "${srcdir}/lib/firmware/${_pkgbase}D80" "${pkgdir}/usr/lib/firmware"

  # Copy source and dkms config
  install -dm 755 "${pkgdir}/usr/src"
  cp -dr --no-preserve=ownership "${srcdir}/usr/src/${_pkgbase}-${pkgver}" "${pkgdir}/usr/src"

  # Prune unwanted files
  rm -f "${pkgdir}/usr/src/${_pkgbase}-${pkgver}/driverctl"
}
