# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lazyfile-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Terminal UI for browsing cloud storage through rclone"
arch=('x86_64')
url="https://github.com/ErickJ3/lazyfile"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3' 'rclone')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ErickJ3/lazyfile/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/lazyfile-ubuntu-x86_64.tar.gz")
sha256sums=('8a8b9321cb7a16b8f2a00f7efce07b72241144cea666267b9ab9b84e3d789cae')
sha256sums_x86_64=('42fe52ec8ec2e4e86db6c568ea641ab294deb820c23036ba67cc64848c22b95f')

package() {
  install -Dm755 lazyfile-ubuntu/lazyfile -t "${pkgdir}/usr/bin"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 lazyfile-ubuntu/README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
