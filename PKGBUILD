# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ftpserver-bin
pkgver=0.16.10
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
sha256sums_x86_64=('48a12cc1a7ce59f84936fafd368028e62884de4c99068bcb9202da0fbad02640')
sha256sums_aarch64=('bf2ab26e0e5c7672785bd6ba7d40d7df37a4586ea33d8b95c68c62e31bd4fff1')

package() {
  install -Dm755 "ftpserver" "${pkgdir}/usr/bin/ftpserver"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
