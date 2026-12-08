# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=alter-zero-bin
pkgver=0.22.0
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
sha256sums_x86_64=('50316b392059f884ee12e408e64ce718c355bfe32a5355ff51f4780d2dbb6299')
sha256sums_aarch64=('1b0f6974aef1ab54b3f8a7f75a90cf99d5e71d398b464c7d8a7735174df17551')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="alter-zero-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="alter-zero-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/alter-zero" "${pkgdir}/usr/bin/alter-zero"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
