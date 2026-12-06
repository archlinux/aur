# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dnvm-bin
pkgver=1.1.4
pkgrel=1
pkgdesc="Install and update .NET SDKs"
arch=('x86_64' 'aarch64')
url="https://github.com/dn-vm/dnvm"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dn-vm/dnvm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dnvm-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dnvm-${pkgver}-linux-arm64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('b9dfc596b490608e5a15f91998fa629b2a718682ef8635a5fe5eb1131764d48c')
sha256sums_aarch64=('355ebbbf24452e0f16435bbed74985b205b4a9b0b53719aecfeedace013cf8c5')

package() {
  install -Dm755 "dnvm" "${pkgdir}/usr/bin/dnvm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
