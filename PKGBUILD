# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gokr-rsync-bin
pkgver=0.3.11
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
sha256sums_x86_64=('16951ac7541d1be399bf8a9213a8d03670b99329f6a773762d067b16b76fe472')
sha256sums_aarch64=('dbc36496f1c34d13ca6f629bb4878408e783c23b52c9fe3d8a1dbcdbeadc62c0')

package() {
  install -Dm755 "gokr-rsync" "${pkgdir}/usr/bin/gokr-rsync"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
