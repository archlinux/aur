# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miabi-bin
pkgver=1.10.36
pkgrel=1
pkgdesc="Self-hosted platform-as-a-service with GitOps, registry and monitoring"
arch=('x86_64' 'aarch64')
url="https://github.com/miabi-io/miabi"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/miabi_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/miabi_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('2600af6d40604b47f2559e185ae1984b1930945225218e29162c714ced10f83e')
sha256sums_aarch64=('bee962f6584d1dfeb553f2e32c476be1b37d43e76aea8e8fd08d60da31d4d7d6')

package() {
  install -Dm755 "miabi" "${pkgdir}/usr/bin/miabi"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
