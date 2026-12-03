# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zeroid-bin
pkgver=1.40.0
pkgrel=1
pkgdesc="Identity management for autonomous AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/highflame-ai/zeroid"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zeroid_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zeroid_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8b991db534347a755b06802a6acb39e859050e813dfb2e5ad8f9b7054dacdb25')
sha256sums_aarch64=('f42ccb13e17cc9399e7353220e84f46b78a9d3bdb5b60c4486a68698fe97d58c')

package() {
  install -Dm755 "zeroid" "${pkgdir}/usr/bin/zeroid"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
