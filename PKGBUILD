# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cml-bin
_pkgname=cml
pkgver=0.20.6
pkgrel=1
pkgdesc="Continuous Machine Learning: CI/CD for machine learning projects"
arch=('x86_64' 'aarch64')
url="https://github.com/iterative/cml"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/iterative/cml/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/cml-linux-x64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/cml-linux-arm64")
sha256sums=('15288d6b8ed3d61dc63c43ac0de19e8944e6428565856e871b05fedf5ab98d3d')
sha256sums_x86_64=('74621a15b0c2cdd2b7751c5eb91228b10661fb0ec21b1564d1146820b5792655')
sha256sums_aarch64=('541b42f1da88d9ca46fb665d5319e93c099d54b4040547524a4b5e4523b355b9')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/cml"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
