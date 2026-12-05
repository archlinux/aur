# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=code-on-incus-bin
pkgver=0.18.0
pkgrel=1
pkgdesc="Run each AI coding agent in its own Incus container"
arch=('x86_64' 'aarch64')
url="https://github.com/mensfeld/code-on-incus"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mensfeld/code-on-incus/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/coi-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/coi-linux-arm64")
sha256sums=('b86b2744481db41ab552d987135c68c38ce3a7a62221b0b696d8dbff1a8147c1')
sha256sums_x86_64=('f889a3be49d283c06256c125e6210ad47a106e73ad79a3bd198537158279c770')
sha256sums_aarch64=('bb559c26b78baa710fc942eb2392a77a432880e3591786852fad342558bacaa2')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/coi"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
