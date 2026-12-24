# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=alter-zero-bin
pkgver=0.25.0
pkgrel=1
pkgdesc="Memory-efficient terminal agent harness for coding and automation"
arch=('x86_64' 'aarch64')
url="https://github.com/linuztx/alter-zero"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/alter-zero-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/alter-zero-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2c80cb9412129d74aedf0edd9f9dbc43db272336bb60f953f5556742541395a0')
sha256sums_aarch64=('f6101d4d99f33f5812d98c5909507093c1882f4b670eb77ad189ab9e2328b3a0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="alter-zero-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="alter-zero-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/alter-zero" "${pkgdir}/usr/bin/alter-zero"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
