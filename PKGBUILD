# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=milvus-backup-bin
pkgver=0.6.3
pkgrel=1
pkgdesc="Backup and restore tool for Milvus"
arch=('x86_64' 'aarch64')
url="https://github.com/zilliztech/milvus-backup"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/milvus-backup_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/milvus-backup_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('606693aca93d9628c78a3629e1c716114a1b255bc5c6d72885691864c0a87539')
sha256sums_aarch64=('b028b68d0d8aaa1c9f089ed71ed68f19be9643d98f9c54c8fec14f874d98532f')

package() {
  install -Dm755 "milvus-backup" "${pkgdir}/usr/bin/milvus-backup"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
