# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hntui-bin
pkgver=0.6.1
pkgrel=1
pkgdesc="Hacker News reader for the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/ahmd-sh/hntui"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ahmd-sh/hntui/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/hntui-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/hntui-linux-arm64.tar.gz")
sha256sums=('567f2da3223d7b13f328b8b33b1106f477750ba9e6259ed80d35e376d03e9bc9')
sha256sums_x86_64=('9790c5a1a10145a86f3dc8c4598f359e5c2e1efa510be7a8c64e2824854a3ea8')
sha256sums_aarch64=('920b471242c5bdcb68ec7b23316b8247aa79980dc44bb019ed45e11dc0918bd7')

package() {
  install -Dm755 "hntui" "${pkgdir}/usr/bin/hntui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
