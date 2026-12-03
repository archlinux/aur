# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=showagent-bin
pkgver=0.18.0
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
sha256sums_x86_64=('eb7b31f9a06add117593a8f6bede5b972eac380b6c9f025979c6a63dd2848dcf')
sha256sums_aarch64=('37950af46330bd258e80ba67080c6961c6a6d751926d00cc88de0fd5bf8f8496')

package() {
  install -Dm755 "showagent" "${pkgdir}/usr/bin/showagent"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
