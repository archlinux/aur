# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tigrisfs-bin
pkgver=1.2.7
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
sha256sums_x86_64=('2275b480ba1d16489cd281656f58b427bb3e94aff8c7cfed703a0aec285edd14')
sha256sums_aarch64=('3cd4b06a85495a02c9c9d6afd6bbf78b1dcbf90be7bbccf04cb8177dca4dbcf3')

package() {
  install -Dm755 "tigrisfs" "${pkgdir}/usr/bin/tigrisfs"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.geesefs" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
