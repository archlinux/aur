# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tigrisfs-bin
pkgver=1.2.6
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
sha256sums_x86_64=('11ce13030e691fb4d3910ac39a20e207d98d72b453f30f308d99f07cf786788d')
sha256sums_aarch64=('141b2f5095de1004ea110ada1fb0e6251698041e1c12dbbc240efb3e83a4d9af')

package() {
  install -Dm755 "tigrisfs" "${pkgdir}/usr/bin/tigrisfs"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.geesefs" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
