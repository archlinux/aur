# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=alter-zero-bin
pkgver=0.26.0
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
sha256sums_x86_64=('7204b1d75ac5f194f35728a5944988cd82d5a72a630acf3e804013810399ec69')
sha256sums_aarch64=('963587e658f201a625d88e7a395168742a3964e453c04836d780b8c70774c1cf')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="alter-zero-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="alter-zero-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/alter-zero" "${pkgdir}/usr/bin/alter-zero"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
