# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lific-bin
pkgver=4.0.0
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
sha256sums_x86_64=('5832135cbf813efa9dbf27f9f9cfbaf0b4e3f9a3e42351ec01be381e92db183e')
sha256sums_aarch64=('71962f2b248659368e1584471d8654d04abc1cc0348ea9847b31445d64395c33')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/lific"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
