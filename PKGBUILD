# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wakaru-bin
pkgver=1.18.0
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
sha256sums_x86_64=('b18d7215a6a7a67a5905507a7d930e393b0c3ad38f3e0a5f43e8ec647cec0b28')
sha256sums_aarch64=('b7a793bd7d873f775a7e7e2be56fee3fe75a20d942c0271a6a725c7d38cd5fa3')

package() {
  install -Dm755 "wakaru" "${pkgdir}/usr/bin/wakaru"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
