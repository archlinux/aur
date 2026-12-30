# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ftpserver-bin
pkgver=0.17.0
pkgrel=1
pkgdesc="FTP server with SFTP, S3, Dropbox and Google Drive backends"
arch=('x86_64' 'aarch64')
url="https://github.com/fclairamb/ftpserver"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ftpserver-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ftpserver-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('7c5ab084137f4da4e42fbc681c91ef73a17732c02540d9083d99d6bc0ba66035')
sha256sums_aarch64=('e7ffe04716ca868dc450cdc2e66766496ec43bed9f534b81bdb2f04a65b489b6')

package() {
  install -Dm755 "ftpserver" "${pkgdir}/usr/bin/ftpserver"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
