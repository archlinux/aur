# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fuel-core-bin
pkgver=0.48.5
pkgrel=1
pkgdesc="Full node for the Fuel v2 blockchain protocol"
arch=('x86_64' 'aarch64')
url="https://github.com/FuelLabs/fuel-core"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/FuelLabs/fuel-core/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fuel-core-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/fuel-core-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('817437b82cb87cb9e947dd8874df2c174878185901ef83617385b0f0824d16e2')
sha256sums_x86_64=('e8212a3501bd16f600bfb7def2b70b248ccadbc26f33c9ec706ccac666bc87b2')
sha256sums_aarch64=('fcd945fc58776a4a75ec2305794d981aaa2015b44fb41a68f6183c2c98e1d87a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="fuel-core-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="fuel-core-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/fuel-core" "${pkgdir}/usr/bin/fuel-core"
  install -Dm755 "${_dir}/fuel-core-keygen" "${pkgdir}/usr/bin/fuel-core-keygen"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
