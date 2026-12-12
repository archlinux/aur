# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=zanadir-bin
pkgver=0.34.0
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
sha256sums_x86_64=('bccf2b544a6e6766f5152402ec555e77ec8fcc789c21542f59e236bace546bf6')
sha256sums_aarch64=('7e94e5a58e4a0b5d755264cc989158f960271b243982cb3a72d30955d7697d2e')

package() {
  install -Dm755 "zanadir" "${pkgdir}/usr/bin/zanadir"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
