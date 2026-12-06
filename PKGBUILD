# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bootloose-bin
pkgver=0.9.6
pkgrel=1
pkgdesc="Manage containers that look like virtual machines"
arch=('x86_64' 'aarch64')
url="https://github.com/k0sproject/bootloose"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/k0sproject/bootloose/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/bootloose-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/bootloose-linux-arm64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('d428b7d31337ac080a4e25b43f40378a74e0add39270ef720dd7b3a5e2739fa6')
sha256sums_aarch64=('c9aaa461f5a1d5d9398f254940103bb5a8dcbc8c2100f1acb9f24432b5d1bc33')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/bootloose"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
