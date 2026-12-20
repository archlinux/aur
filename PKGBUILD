# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=scrutineer-bin
pkgver=2026.12.19.1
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
sha256sums_x86_64=('d31c70489bb4065509ff7ba9016fcea17db1b81220345208781381262bdf3972')
sha256sums_aarch64=('96e5d6d15dc5f8e1c0faca6747d8ca92120b9d12dca37c7f87eb6e58e5bc677b')

package() {
  install -Dm755 "./scrutineer" "${pkgdir}/usr/bin/scrutineer"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
