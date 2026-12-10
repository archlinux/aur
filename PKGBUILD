# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=deeporg-bin
pkgver=3.28.29
pkgrel=1
pkgdesc="DeepORG (formerly GraphJin) one AI agent for your whole organization: databases, APIs, files, and code over MCP"
arch=('x86_64' 'aarch64')
url="https://github.com/dosco/deeporg"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/deeporg_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/deeporg_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('93a667c3efdc9a733c870eedd82335ce1f4077521367cf865331cf337e2ada8d')
sha256sums_aarch64=('c5d6dd52fb8ec290387c6d468c690955e1694982b8a4c3531ef6db21eb8e2a9c')

package() {
  install -Dm755 "deeporg" "${pkgdir}/usr/bin/deeporg"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
