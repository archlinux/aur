# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=adguarddnscli-bin
pkgver=0.2.3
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
sha256sums_x86_64=('68f76cb7ce77e96ea74949e0dca7c3082d835ca016c927c15d7ced5c9c5056b1')
sha256sums_aarch64=('72d47e57bd7e8c72c8152659ea9d3aed07e0a6fbc8e81a52b9182b4d243a43f1')

package() {
  install -Dm755 "./AdGuardDNSCLI/adguarddns-cli" "${pkgdir}/usr/bin/adguarddns-cli"
  install -Dm644 "./AdGuardDNSCLI/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./AdGuardDNSCLI/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
