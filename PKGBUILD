# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=procoder-bin
pkgver=3.14.1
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
sha256sums_x86_64=('d33418b78b64f572e7f3ce9a9b6b95599d11642f0567dd4bfb5d61a001e4e2dc')
sha256sums_aarch64=('46307ca40d3d3f3677d6df6e50a316f531457ec3931ff2a4993f4635c3d41e41')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/procoder"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
