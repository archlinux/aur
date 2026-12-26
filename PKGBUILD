# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=slacrawl-bin
pkgver=0.14.0
pkgrel=1
pkgdesc="Slack command-line client with a SQLite backend"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/slacrawl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/openclaw/slacrawl/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/slacrawl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/slacrawl_${pkgver}_linux_arm64.tar.gz")
sha256sums=('021abf1cacb291c2b0be92ab078d6c336f859f1bec9a3a3afbc039362971e31e')
sha256sums_x86_64=('444ec37d3a611b5e1751235cb1cbe89fbacc52c70023cb9c6272ab6406c0640c')
sha256sums_aarch64=('f16584ab83d7a9e2914d2325708d0aa8ee47fbe864027dd673442396ea269887')

package() {
  install -Dm755 "./slacrawl" "${pkgdir}/usr/bin/slacrawl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
