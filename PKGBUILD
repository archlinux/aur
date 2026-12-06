# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=scrutineer-bin
pkgver=2026.12.05.1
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
sha256sums_x86_64=('1efde512132fad0688574d9e4cbef38f10b23f9590d079686c198c530d6254f9')
sha256sums_aarch64=('efe3aee007ae635da7557958b5106c5fd7e866481d4b8ad1a1f657545c08cfc0')

package() {
  install -Dm755 "./scrutineer" "${pkgdir}/usr/bin/scrutineer"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
