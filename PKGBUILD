# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tigrisfs-bin
pkgver=1.2.5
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
sha256sums_x86_64=('7bdfb59665c31fe9d5a7d62b17d133ee749db883ef73b6f2febb5ca6e56b1b9f')
sha256sums_aarch64=('add3b693ba5e7d1fb4c7a2647c772a68ae7f93711affa02758b04754d67f3b6c')

package() {
  install -Dm755 "tigrisfs" "${pkgdir}/usr/bin/tigrisfs"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.geesefs" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
