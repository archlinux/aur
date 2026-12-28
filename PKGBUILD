# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pentest-swarm-ai-bin
pkgver=0.4.10
pkgrel=1
pkgdesc="Open-source autonomous AI pentester (the open-source XBOW alternative)"
arch=('x86_64' 'aarch64')
url="https://github.com/Armur-Ai/Pentest-Swarm-AI"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Armur-Ai/Pentest-Swarm-AI/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/pentestswarm-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/pentestswarm-linux-arm64")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('b6a692bc92dc710f19222d880e321a1270129af37b9ff9c4fea0d6ca7cdd2737')
sha256sums_aarch64=('b5273bcf8ae9898754a413caf31a3ffa0d0723c8d6d93991224081ac49055048')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/pentestswarm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
