# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=slacrawl-bin
pkgver=0.12.1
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
sha256sums_x86_64=('14f89b55f1a54f76cffbc0981193b90b9af9c6beed58ba933affccae90dfa4db')
sha256sums_aarch64=('9f339809d5eae9b73e04a3dbb6dbbb09f7e3c0761fb6edcbd2ae80c0973e048a')

package() {
  install -Dm755 "./slacrawl" "${pkgdir}/usr/bin/slacrawl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
