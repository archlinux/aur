# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=saveany-bot-bin
pkgver=1.1.2
pkgrel=1
pkgdesc="Save Any Telegram File to Anywhere (Alist, Disk, Webdav, S3, Rclone...) . Support restrict saving content and files beyond telegram"
arch=('x86_64' 'aarch64')
url="https://github.com/krau/SaveAny-Bot"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/saveany-bot-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/saveany-bot-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('55963c0136f98bb4b9cddbd36c1351cde13f93280243446f7e077d4ec636d02a')
sha256sums_aarch64=('b8b63edcfcef251053b72563648c0be81671ef6296c28c63f6a5b6eaf3afdda4')

package() {
  install -Dm755 "saveany-bot" "${pkgdir}/usr/bin/saveany-bot"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
