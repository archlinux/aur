# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miabi-bin
pkgver=1.10.39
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
sha256sums_x86_64=('b194a0189e41d30e7a7ea922badf99d63304c9dcfa95a715e2978e6427c0f34b')
sha256sums_aarch64=('ea7a294227c7dcde339573e8c140c8d70c24292333888a21316b7df05f3bc0ed')

package() {
  install -Dm755 "miabi" "${pkgdir}/usr/bin/miabi"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
