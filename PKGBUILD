# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=miao-bin
_pkgname=miao
pkgver=0.5.42
pkgrel=1
pkgdesc="Terminal AI coding agent that works with your own model providers"
arch=('x86_64' 'aarch64')
url="https://github.com/mttydev/miao"
license=('MIT')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/miao-linux-x64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/miao-linux-arm64.tar.gz")
sha256sums_x86_64=('99c1513cf3358c982c8bb6864a84f9e761c144eebf717b62f8e5728e9ab835e3')
sha256sums_aarch64=('2ee2bd0432f549d391f607609f494ed095cdd9d9c24adf12de201c1694d05c76')

package() {
  install -Dm755 miao miao-remote -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
