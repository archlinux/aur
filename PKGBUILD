# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=paca-bin
pkgver=0.22.2
pkgrel=1
pkgdesc="Non-profit, community-owned and free forever: an AI-native, open-source alternative to Jira, Trello, ClickUp & Monday, where humans and AI agents work as equals on the same Scrum board"
arch=('x86_64' 'aarch64')
url="https://github.com/Paca-AI/paca"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Paca-AI/paca/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/paca-acp-bridge_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/paca-acp-bridge_${pkgver}_linux_arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('98ec58f45c5172998fadc68ef160768433a8f7be2a606b332a2198506ec374f1')
sha256sums_aarch64=('661ee70b646865060ee3cb5c48e9c895282ab7a048ec47a8c0f90b777d546609')

package() {
  install -Dm755 "paca-acp-bridge" "${pkgdir}/usr/bin/paca-acp-bridge"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
