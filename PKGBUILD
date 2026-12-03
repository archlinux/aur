# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dependency-validator-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="Check whether the versions of specified libraries are up to date"
arch=('x86_64' 'aarch64')
url="https://github.com/Cadeusept/dependency-validator"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dependency-validator-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dependency-validator-linux-arm64.tar.gz")
sha256sums_x86_64=('cd38190ed99505566f6c1f1505f3d5c2e25aa7b8d8996b2326eda53d62746a9a')
sha256sums_aarch64=('a3614b0b4e96d0b833d392bcc7a59790c3261eb9f9d9071757bf02b256d4cb75')

package() {
  install -Dm755 "dependency-validator" "${pkgdir}/usr/bin/dependency-validator"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
