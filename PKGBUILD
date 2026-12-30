# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=scrutineer-bin
pkgver=2026.12.28.1
pkgrel=1
pkgdesc="Security review tool for software projects"
arch=('x86_64' 'aarch64')
url="https://github.com/alpha-omega-security/scrutineer"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/scrutineer-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/scrutineer-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('c36c316a104638a19b6c2374759d59618826aba7c2e24f4a4c91c616d62fa94c')
sha256sums_aarch64=('ab6469def2ca72de9fd56f732d0dc8b5605f529ec4723a3e98ed3c2b7a9e8808')

package() {
  install -Dm755 "./scrutineer" "${pkgdir}/usr/bin/scrutineer"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
