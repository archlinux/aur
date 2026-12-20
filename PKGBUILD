# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nanopi-bin
pkgver=0.19.2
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
sha256sums_x86_64=('ccd77255e9acad385f8b6b4bf968ec6b5f0b728393f0537fb50eca23af4ddcb2')
sha256sums_aarch64=('9c19bcaa91744d06f978e8d82289e821db2309b189657c2d02b53f01c9fbd302')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/nanopi"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
