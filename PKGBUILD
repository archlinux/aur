# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=obsidianarc-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Self-hosted AI platform with multi-provider routing, usage tracking and admin console"
arch=('x86_64' 'aarch64')
url="https://github.com/OnyxAxisOwO/ObsidianArc"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/obsidian-arc_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/obsidian-arc_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ac924c99942f0363160243e270bfebe47505c8027d3598fa70ef5880758c6ce4')
sha256sums_aarch64=('728a680c55726178abd0cc83dfc1c0d195e374f84284803072cf607c92c7389f')

package() {
  install -Dm755 "./obsidian-arc" "${pkgdir}/usr/bin/obsidian-arc"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
