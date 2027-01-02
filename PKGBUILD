# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=paca-bin
pkgver=0.25.0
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
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/paca_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/paca_${pkgver}_linux_arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('aaf31b72f3c9c3d7686319951cf045bed1bb5581fa031b7e0226ca946bc91adf')
sha256sums_aarch64=('73bc8e77962824e33153742e8003997f1a46ef3ab5a805d44483f62a64637b85')

package() {
  install -Dm755 "paca" "${pkgdir}/usr/bin/paca"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
