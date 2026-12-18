# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=alter-zero-bin
pkgver=0.24.0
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
sha256sums_x86_64=('637eb49b8aaab0b79df1d4e1bb06c302ff6ac3411476897b2fca9bb8757ec7e4')
sha256sums_aarch64=('159b25770550ca90792330a97a5c30bd15119d85d099d0897850fdd700a3f1ad')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="alter-zero-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="alter-zero-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/alter-zero" "${pkgdir}/usr/bin/alter-zero"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
