# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gobackup-bin
pkgver=3.1.2
pkgrel=1
pkgdesc="Scheduled backups of databases and files to cloud storage"
arch=('x86_64' 'aarch64')
url="https://github.com/gobackup/gobackup"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/gobackup-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/gobackup-linux-arm64.tar.gz")
sha256sums_x86_64=('08ac99d69f4f01a121a547cbd47791ef1bbb4c64c2722957bdb07306957b875e')
sha256sums_aarch64=('685a3f6f4ab2d76bb929a2f8df72170d01357786d641f1ac6e89c7fe0cb2e35d')

package() {
  install -Dm755 "gobackup" "${pkgdir}/usr/bin/gobackup"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
