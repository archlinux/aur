# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=showagent-bin
pkgver=0.17.0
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
sha256sums_x86_64=('50dff2fe95c45c4d58f5f3f8c6f2dce1a63d328dfd814658cecb47255d9828e7')
sha256sums_aarch64=('991868b9c294bb4b77328de1618295bc217b6ee5b5acf88a4205148eca1cdc73')

package() {
  install -Dm755 "showagent" "${pkgdir}/usr/bin/showagent"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
