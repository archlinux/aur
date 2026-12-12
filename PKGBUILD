# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zot-agent-bin
pkgver=0.5.5
pkgrel=1
pkgdesc="Lightweight coding agent harness"
arch=('x86_64' 'aarch64')
url="https://github.com/patriceckhart/zot"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'zot')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zot_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zot_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8cf8162b22f5b75f7210dd3e0c664d71925af04fe34c5b20fbbb5bc6e77a13c6')
sha256sums_aarch64=('14346a4a200fc4397c81039d3257d6df00348d3dbef71cda9abeb1c940891022')

package() {
  install -Dm755 "zot" "${pkgdir}/usr/bin/zot"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
