# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=watt-bin
pkgver=2.0.0rc2
pkgrel=1
pkgdesc="CPU frequency and power management utility"
arch=('x86_64' 'aarch64')
url="https://github.com/NotAShelf/watt"
license=('MPL-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_tag="v2.0.0-rc2"
_dl="${url}/releases/download/${_tag}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/NotAShelf/watt/${_tag}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/watt-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/watt-linux-arm64")
sha256sums=('dc85005949e0479365d7828d938e0ecbe46990076ee90166f4c6f062c515ecae')
sha256sums_x86_64=('a109df428cbd165d9dcbd569b59403f4d695b3f62537c3f67595ff67929e9f65')
sha256sums_aarch64=('3be9818867da830189c580213ce37946f2678e41aef129cd963b2b19206c7be7')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/watt"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
