# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mwb-linux-bin
pkgver=0.6.5
pkgrel=1
pkgdesc="Mouse Without Borders for Linux, sharing keyboard, mouse and clipboard with Windows"
arch=('x86_64' 'aarch64')
url="https://github.com/lucky-verma/mwb-linux"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/lucky-verma/mwb-linux/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/mwb-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/mwb-linux-arm64")
sha256sums=('1bcb1eafb6809c53bd056d59c8a42178191b19726253e687700ca1efb6676f85')
sha256sums_x86_64=('49527c756dd30263815a4da6221d1f2470bfc2e51c2f869d52e399a1d10b49ed')
sha256sums_aarch64=('a6c063fba0046f2a2666b91788ecf88f22845e35d577f1b09ce656eb80530563')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/mwb"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
