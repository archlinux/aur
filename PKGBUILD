# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=score-compose-bin
pkgver=0.52.0
pkgrel=1
pkgdesc="Reference Score implementation for Docker Compose"
arch=('x86_64' 'aarch64')
url="https://github.com/score-spec/score-compose"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/score-compose_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/score-compose_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('c4cb4a1b8dfb15bddb77797a7b2f772108f172c878906be4a739d2ae0143c510')
sha256sums_aarch64=('6aad406a3a772c952315d925f07f74edf0daa59ffff6f2575bfaefbd698c2d0f')

package() {
  install -Dm755 "score-compose" "${pkgdir}/usr/bin/score-compose"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
