# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=slacrawl-bin
pkgver=0.13.2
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
sha256sums_x86_64=('f73c5815b108fb6f5984040f86ce5d0dffa26eaa19ea1e8aece37169f6503ff3')
sha256sums_aarch64=('9560f5316b16612cc9cea849d67160afc03022d2ad47599398e58671b04181bb')

package() {
  install -Dm755 "./slacrawl" "${pkgdir}/usr/bin/slacrawl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
