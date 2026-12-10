# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=etcd-defrag-bin
pkgver=0.49.0
pkgrel=1
pkgdesc="Smarter etcd defragmentation tool"
arch=('x86_64' 'aarch64')
url="https://github.com/ahrtr/etcd-defrag"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ahrtr/etcd-defrag/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/etcd-defrag-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/etcd-defrag-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('58cb51bbe8ddf9ad37ab00a5cbb7bbb3d06c7155cca0229056c673083b74f43e')
sha256sums_x86_64=('33a9fa2c9ca95ee74331104c732fec94d348724feab8dac0a0bf7adbdac01c94')
sha256sums_aarch64=('e139b4cb3f0915492a8b0f37ba18b37c08de02654b90fb4f9ea52e3a4e8cee90')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="etcd-defrag-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="etcd-defrag-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/etcd-defrag" "${pkgdir}/usr/bin/etcd-defrag"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
