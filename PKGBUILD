# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=milvus-backup-bin
pkgver=0.6.4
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
sha256sums_x86_64=('dd4c2a6181aba2b9c65b34d29f7cb9d23d425c6c60c9a0e1105377a68b972a1b')
sha256sums_aarch64=('f40da61862c2469efe0e2a6bb1d17166e157500b35a714cb1650b344764c0dfc')

package() {
  install -Dm755 "milvus-backup" "${pkgdir}/usr/bin/milvus-backup"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
