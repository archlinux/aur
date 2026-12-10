# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pixivbiu-bin
pkgver=3.2.1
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
sha256sums_x86_64=('39ee9a3b419bb7a0ed5b114056c9d30f4c71128ac22d159b944d1e362d5df7f0')
sha256sums_aarch64=('052a530bc6a7d8862ce5e73f669ea6296a34b92240407f2cf48b27ebb96bba00')

package() {
  install -Dm755 "pixivbiu" "${pkgdir}/usr/bin/pixivbiu"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
