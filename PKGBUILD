# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miabi-bin
pkgver=1.10.41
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
sha256sums_x86_64=('4b56e6954f0bdbdfa75b6b1f0e7dc63a55e996cfc587a872dece6f4e3b6c49dc')
sha256sums_aarch64=('f522bfe8900269e94457171466b44ec38b0748efa39dfa83811a491fc14b2754')

package() {
  install -Dm755 "miabi" "${pkgdir}/usr/bin/miabi"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
