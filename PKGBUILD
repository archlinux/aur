# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=paca-bin
pkgver=0.23.0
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
sha256sums_x86_64=('6817445309a92ffbebabb8851b045f471b6410d34fcfce7ab007e813dcec1f74')
sha256sums_aarch64=('4322b54194f1047a43b49dfe11ad12d9fa7cc935b4883760cf107485924c4a66')

package() {
  install -Dm755 "paca-acp-bridge" "${pkgdir}/usr/bin/paca-acp-bridge"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
