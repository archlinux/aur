# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nanopi-bin
pkgver=0.18.9
pkgrel=1
pkgdesc="Small statically linked terminal coding agent for low-resource Linux machines"
arch=('x86_64' 'aarch64')
url="https://github.com/ChrisZhangJin/nanopi"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug' '!strip')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ChrisZhangJin/nanopi/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/nanopi-v${pkgver}-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/nanopi-v${pkgver}-linux-aarch64-musl")
sha256sums=('42d10bc678d75ffc9fdbd50b6c41df997a2af487e68831812c15161eb28763e2')
sha256sums_x86_64=('f60dec8f3d89fc5574ff47f5b02eb977e7e0ff251ba19591386bc4e2a566651d')
sha256sums_aarch64=('2c0821af0f7038f6a04ed6d52edce2f216a87f55271316b30697b3bd4701568b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/nanopi"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
