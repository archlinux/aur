# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nanopi-bin
pkgver=0.19.0
pkgrel=1
pkgdesc="Small statically linked terminal coding agent for low-resource Linux machines"
arch=('x86_64' 'aarch64')
url="https://github.com/ChrisZhangJin/nanopi"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug' '!strip')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ChrisZhangJin/nanopi/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/nanopi-v${pkgver}-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/nanopi-v${pkgver}-linux-aarch64-musl")
sha256sums=('42d10bc678d75ffc9fdbd50b6c41df997a2af487e68831812c15161eb28763e2')
sha256sums_x86_64=('23595316c7efbf6f72be620d17d16e1c08edc211f8ccf35c824e7a774b0c27cd')
sha256sums_aarch64=('021633de124af08b5e3874a92f180640a05c920b1d9d302dde377a1fa4b25acd')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/nanopi"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
