# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=git-hound-bin
pkgver=3.2
pkgrel=1
pkgdesc="GitHub reconnaissance tool that finds leaked secrets in code"
arch=('x86_64')
url="https://github.com/tillson/git-hound"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/tillson/git-hound/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/git-hound_linux_amd64.zip")
sha256sums=('263a3f9f64a341465462abc9ad537c795b1f43a3d464b34884dfff7027894125')
sha256sums_x86_64=('8d4ed7284d072af6b54953cbd840752a288d6b115f7be25a03776a62d0345281')

package() {
  install -Dm755 "git-hound" "${pkgdir}/usr/bin/git-hound"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
