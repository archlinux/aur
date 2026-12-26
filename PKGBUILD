# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pingclair-bin
pkgver=0.2.6
pkgrel=1
pkgdesc="Web server and reverse proxy built on Cloudflare Pingora"
arch=('x86_64' 'aarch64')
url="https://github.com/dorianverlaine/pingclair"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dorianverlaine/pingclair/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pingclair-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pingclair-linux-aarch64.tar.gz")
sha256sums=('6c00b3d23697b9e7c39b962979bc769dd4b90a1bae52f0b67f487b2c561f1c13')
sha256sums_x86_64=('0c84b586b6c9db26848aaccd5550e73242df5df797c249b92dec88ce658af215')
sha256sums_aarch64=('d7df543b0c7ec00f7f7dafaf273f64f88934f6fc070b7d8bc1f9cd57e29200b9')

package() {
  install -Dm755 "pingclair" "${pkgdir}/usr/bin/pingclair"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
