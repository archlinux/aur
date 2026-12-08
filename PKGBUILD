# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adguarddnscli-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="Client for AdGuard DNS"
arch=('x86_64' 'aarch64')
url="https://github.com/AdguardTeam/AdGuardDNSCLI"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/AdGuardDNSCLI_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/AdGuardDNSCLI_linux_arm64.tar.gz")
sha256sums_x86_64=('f4c275beeddef3a7f52c5a32c0f9c9a64c4bd0f079ea287bc40e4109cd714f70')
sha256sums_aarch64=('1c2cc408abf91b7e5470830e639966148f6068cd26c42fb29423ec3b60d7e568')

package() {
  install -Dm755 "./AdGuardDNSCLI/adguarddns-cli" "${pkgdir}/usr/bin/adguarddns-cli"
  install -Dm644 "./AdGuardDNSCLI/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./AdGuardDNSCLI/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
