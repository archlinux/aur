# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=graymatter-bin
pkgver=0.22.0
pkgrel=1
pkgdesc="Persistent memory for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/angelnicolasc/graymatter"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/graymatter_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/graymatter_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b1a782befca75907c51707b763f20869b34bca1920301c101bcd51599085af99')
sha256sums_aarch64=('413b53822fcafd44e800593706d923fab507e69b7e12507f7849e2b432f68f67')

package() {
  install -Dm755 "graymatter" "${pkgdir}/usr/bin/graymatter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
