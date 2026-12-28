# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=saveany-bot-bin
pkgver=1.1.1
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
sha256sums_x86_64=('0086cf2955f21fdb7cef9ebbfce891a46918d65b65fd40788df3ed359885526c')
sha256sums_aarch64=('b1337bb8eadffc64125a0832e1d814743b438e5459e933bd217b4b7df64a973d')

package() {
  install -Dm755 "saveany-bot" "${pkgdir}/usr/bin/saveany-bot"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
