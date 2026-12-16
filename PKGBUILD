# Maintainer: Antoine Viallon <antoine@lesviallon.fr>

_pkgname=brcmfmac-wedge
pkgname=${_pkgname}-dkms
pkgver=1.0.0
pkgrel=1
pkgdesc='Out-of-tree brcmfmac driver with firmware-wedge recovery for the Apple MacBookAir9,1 (BCM4377)'
arch=('x86_64')
url="https://github.com/aviallon/${pkgname}"
license=('ISC')
depends=('dkms')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('cee183ccce5b1ef2079151ac6bb5c69c653b3d6463002dbdfee1d68acee0868a')

package() {
  local dst="${pkgdir}/usr/src/${_pkgname}-${pkgver}"

  install -d "${dst}"
  cp -a --no-preserve=ownership "${srcdir}/${pkgname}-${pkgver}/." "${dst}/"
  sed -i "s/^PACKAGE_VERSION=.*/PACKAGE_VERSION=\"${pkgver}\"/" "${dst}/dkms.conf"
}
