# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pixivbiu-bin
pkgver=3.2.2
pkgrel=1
pkgdesc="Pixiv browsing and download client with a web UI"
arch=('x86_64' 'aarch64')
url="https://github.com/txperl/PixivBiu"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/PixivBiu_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/PixivBiu_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('0e51a696dae02201906ddd6a1faf09c73c3f142d9ee506f223016bacea39b535')
sha256sums_aarch64=('502c9eeee19a650244c05beab6d90b1e81e611285a2268f9131fcbf98390931a')

package() {
  install -Dm755 "pixivbiu" "${pkgdir}/usr/bin/pixivbiu"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
