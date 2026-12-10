# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=procoder-bin
pkgver=3.15.0
pkgrel=1
pkgdesc="Senior-developer discipline for AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/azrtydxb/procoder"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/azrtydxb/procoder/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/procoder-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/procoder-linux-arm64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('1d1b6b11bf55ebe17bdc1dee704bbcd9580a757cd33dbe4b71b633a8c3c305d0')
sha256sums_aarch64=('768a858002d4409aef281ea51c4c23287670af6b9def61a535c56b313fc8ffea')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/procoder"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
