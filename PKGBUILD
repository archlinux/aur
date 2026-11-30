# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ftpserver-bin
pkgver=0.16.9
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
sha256sums_x86_64=('980faecca7af234d489e99674c07598a01fc484e171b819f165bf1ba4525bdb8')
sha256sums_aarch64=('d3d4672d34965788b36e11d241f368c71ceabd848f73389093a5e866bdb6f3dc')

package() {
  install -Dm755 "ftpserver" "${pkgdir}/usr/bin/ftpserver"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
