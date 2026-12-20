# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=drako-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="Grid-based command-deck launcher for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/lucky7xz/drako"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/drako_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/drako_Linux_arm64.tar.gz")
sha256sums_x86_64=('d0a6f995933f7d47eda8158edcf60f305d7197b49b6a026260b4b911792629f7')
sha256sums_aarch64=('2dedfa31893b5b329af232fa67b95efc3b811f5d9688b07d3b87821e8d524e65')

package() {
  install -Dm755 "drako" "${pkgdir}/usr/bin/drako"
  install -Dm644 "LICENCE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
