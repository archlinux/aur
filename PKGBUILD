# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pentest-swarm-ai-bin
pkgver=0.4.1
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
sha256sums_x86_64=('f535d35700b278a3904e33e9a84c8dc583457d1f30cfba195692c29052aa91b3')
sha256sums_aarch64=('1c86968a6cc659003ac2b48dd27a7f3cc48145dcf252e034aafce7940920154d')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/pentestswarm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
