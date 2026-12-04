# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=exiflooter-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Find geolocation data in image URLs and directories, with OpenStreetMap integration"
arch=('x86_64' 'aarch64')
url="https://github.com/aydinnyunus/exiflooter"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/exifLooter_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/exifLooter_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('87f4c074542d87bc5c14f2be994f7af96bec71449609b6cfb2362bbada6bf160')
sha256sums_aarch64=('cb6c1016c8525e8c5dc58e92c17e8ea364f751bee5813c8344693a3bddb2f1d6')

package() {
  install -Dm755 "exifLooter" "${pkgdir}/usr/bin/exifLooter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
