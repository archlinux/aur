# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=parlay-bin
pkgver=0.11.1
pkgrel=1
pkgdesc="Enrich SBOMs with data from third-party services"
arch=('x86_64' 'aarch64')
url="https://github.com/snyk/parlay"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/snyk/parlay/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/parlay_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/parlay_Linux_arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('e39411479af64bb15c661990ae01cf2e085b9a04d43744355583d749ca578fa6')
sha256sums_aarch64=('86937ca17292d4627f578346bafae1fa5194ed60b0306c6903c8a08618bede21')

package() {
  install -Dm755 "parlay" "${pkgdir}/usr/bin/parlay"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
