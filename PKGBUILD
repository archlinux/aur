# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=deepx-code-bin
pkgver=0.2.116
pkgrel=1
pkgdesc="DeepSeek coding agent with code graph and OCR support"
arch=('x86_64' 'aarch64')
url="https://github.com/itmisx/deepx-code"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/deepx_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/deepx_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('eb4be715702e376f245453509a26fdf3f402a03897962b7ad6a4ced756609e6c')
sha256sums_aarch64=('97d9bbc566d739e7a8c73b67330bea9d8808fc8441e507bfe073f478fb964295')

package() {
  install -Dm755 "deepx" "${pkgdir}/usr/bin/deepx"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
