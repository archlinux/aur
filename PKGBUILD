# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lific-bin
pkgver=3.0.5
pkgrel=1
pkgdesc="Local-first, lightweight issue tracker"
arch=('x86_64' 'aarch64')
url="https://github.com/VoidNullable/lific"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/VoidNullable/lific/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/lific-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/lific-linux-aarch64")
sha256sums=('eea6648f7d5c389db3a7ed39a7d450a7b0a34749aeae9afab8e3471dcf8fde96')
sha256sums_x86_64=('ffc3d687e0bb5b9e0f49c628c5063a9c0368b37ec5cd29c2ec30e384674034f3')
sha256sums_aarch64=('7663a6d9f69a2fdb82323b8fb0b29759e5e1a942285c1f04eb412ab0974eceb3')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/lific"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
