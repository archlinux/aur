# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gokr-rsync-bin
pkgver=0.3.10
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
sha256sums_x86_64=('363089758d6034b1806b88b99b2bfc715d5394b112158f0f3eb8e58e2bbc6b84')
sha256sums_aarch64=('9847e925e0d5ab004d7c333203f7a98d78080d2da243b251b2eb9fe98fa2896a')

package() {
  install -Dm755 "gokr-rsync" "${pkgdir}/usr/bin/gokr-rsync"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
