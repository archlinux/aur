# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wakaru-bin
pkgver=1.19.0
pkgrel=1
pkgdesc="JavaScript decompiler for modern frontend bundles"
arch=('x86_64' 'aarch64')
url="https://github.com/pionxzh/wakaru"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/pionxzh/wakaru/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wakaru-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wakaru-linux-arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('023da90ef8ee72fc131e56350e65a04b01f42b0bf0bb7c91b82a083d6d5911e0')
sha256sums_aarch64=('2f208ac91fc453f10f6e25a4e63676716cc941376815bc64fdb236f246a4848b')

package() {
  install -Dm755 "wakaru" "${pkgdir}/usr/bin/wakaru"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
