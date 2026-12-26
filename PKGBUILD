# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=heygen-cli-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Create AI videos from the terminal with HeyGen"
arch=('x86_64' 'aarch64')
url="https://github.com/heygen-com/heygen-cli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/heygen_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/heygen_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e52e9828d885e9f51b897d801fe09ac90741bacf92509c665b0f0e9fa53aecee')
sha256sums_aarch64=('e5302044899f489fcbbeadf22515e14a441c44d8c3d5d4da13d79000de510f5b')

package() {
  install -Dm755 "heygen" "${pkgdir}/usr/bin/heygen"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
