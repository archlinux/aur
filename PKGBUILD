# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=fuelup-bin
pkgver=0.29.0
pkgrel=1
pkgdesc="Fuel toolchain installer"
arch=('x86_64' 'aarch64')
url="https://github.com/FuelLabs/fuelup"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/FuelLabs/fuelup/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/fuelup-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/fuelup-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('ed16b10fe9337d0be96faee12fdb52fc946b9c07424b3c9da4c9103b57040d27')
sha256sums_aarch64=('0ec4cae331d57ce711ecc9db2b6e66f32e6f44dbf56613497a051b6e1dda80da')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="fuelup-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="fuelup-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/fuelup" "${pkgdir}/usr/bin/fuelup"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
