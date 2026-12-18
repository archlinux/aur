# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tigrisfs-bin
pkgver=1.2.8
pkgrel=1
pkgdesc="High performance FUSE filesystem for AI workloads with S3 compatible backends"
arch=('x86_64' 'aarch64')
url="https://github.com/tigrisdata/tigrisfs"
license=('Apache-2.0')
depends=('fuse3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tigrisfs_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tigrisfs_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b9ac2d7c1c7e63e0020a5a24818de225589cee03f42040217b80dc8237aa4b03')
sha256sums_aarch64=('893ee40681f10c523959610005756c6a5dbca54b66fc8886d7c77bfb53096e8c')

package() {
  install -Dm755 "tigrisfs" "${pkgdir}/usr/bin/tigrisfs"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.geesefs" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
