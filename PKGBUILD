# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=octo-agent-bin
pkgver=1.18.2
pkgrel=1
pkgdesc="Self-hosted AI agent in a single binary"
arch=('x86_64' 'aarch64')
url="https://github.com/open-octo/octo-agent"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/octo_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/octo_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('03df5f7fef6da7ba9e7cdd6a276b116f2d21232afa6bebdafcabd31e07a5fe05')
sha256sums_aarch64=('254acdd8731e83250a8e626749682fbe79b3e945c042dd7a0b8844942da46bb4')

package() {
  install -Dm755 "octo" "${pkgdir}/usr/bin/octo"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
