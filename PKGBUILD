# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=saveany-bot-bin
pkgver=1.1.0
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
sha256sums_x86_64=('b8eb974cc635e38210224f61fd3c2708185fa3b8ca95d8d08cb9665e388437f2')
sha256sums_aarch64=('3d6e808206124243611015160863ae10f76c047d4ba809dcd59e633d68d544bd')

package() {
  install -Dm755 "saveany-bot" "${pkgdir}/usr/bin/saveany-bot"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
