# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=showagent-bin
pkgver=0.19.0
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
sha256sums_x86_64=('de4b551e9c24861a4701ba0d4954a3bec46bd9b04f2354d103011c33cac02617')
sha256sums_aarch64=('685c3c5369e8db6bcab035ef1cb9a703145231aada6cdfcb1f2ef8c48e497b12')

package() {
  install -Dm755 "showagent" "${pkgdir}/usr/bin/showagent"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
