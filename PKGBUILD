# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gokr-rsync-bin
pkgver=0.3.12
pkgrel=1
pkgdesc="rsync implementation in Go: client and server for sending and receiving files"
arch=('x86_64' 'aarch64')
url="https://github.com/gokrazy/rsync"
license=('BSD-3-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rsync_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rsync_Linux_arm64.tar.gz")
sha256sums_x86_64=('0be5745a035e8e6021af32061d442a0de0903e96cff90e8eb2b8e3483773cb53')
sha256sums_aarch64=('9f07c41ce1489a5a3d0e9618b240fe3df6c71c84b7e53f45369455a4af75a830')

package() {
  install -Dm755 "gokr-rsync" "${pkgdir}/usr/bin/gokr-rsync"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
