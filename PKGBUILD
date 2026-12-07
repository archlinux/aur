# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pagesift-bin
pkgver=1.8.1
pkgrel=1
pkgdesc="Local-first web and document ingestion engine"
arch=('x86_64' 'aarch64')
url="https://github.com/yolow92/pagesift"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pagesift-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pagesift-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2a9a038d4897b49c5253f05f968a49caaf6d3762e9be0072ccf5041367412e46')
sha256sums_aarch64=('7c67934ffa7011bb8a794bf5e68b3b9855749bf50efb04da108aa2d23761e073')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pagesift-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="pagesift-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/pagesift" "${pkgdir}/usr/bin/pagesift"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
