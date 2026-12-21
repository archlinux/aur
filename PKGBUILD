# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=showagent-bin
pkgver=0.21.0
pkgrel=1
pkgdesc="Find local coding agent sessions and switch agents mid-task without losing the conversation"
arch=('x86_64' 'aarch64')
url="https://github.com/aytzey/showagent"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/showagent_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/showagent_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('130f45018a3cb9fa34a46747a54b8fdc911049168002c2fecf7b8e97cea08dfe')
sha256sums_aarch64=('614d468233a1a23ab737a9b7ac74000f42007dfe0d73db4ef6af8174492441dc')

package() {
  install -Dm755 "showagent" "${pkgdir}/usr/bin/showagent"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
