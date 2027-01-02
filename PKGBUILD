# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zanadir-bin
pkgver=0.35.0
pkgrel=1
pkgdesc="CI/CD security tool that finds missing pipeline security checks"
arch=('x86_64' 'aarch64')
url="https://github.com/MustacheCase/zanadir"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/zanadir_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/zanadir_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('2f14c9357487c85894857683765927142aaf779a7c4c140eee7f74c7da2a6460')
sha256sums_aarch64=('20dcb53a57fedaa30874f020fb196a234f9a056df4ec87bd6977f44c36d36586')

package() {
  install -Dm755 "zanadir" "${pkgdir}/usr/bin/zanadir"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
