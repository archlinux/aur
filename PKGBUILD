# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pixivbiu-bin
pkgver=3.3.0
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
sha256sums_x86_64=('86d92c54815e74511a9abbd2d7c0c073343d65aebcd04fbf6132ceb578490777')
sha256sums_aarch64=('55519c7a1942ec80741cce5daf488796ff89a439f77ea888ee3393bd421ea1a0')

package() {
  install -Dm755 "pixivbiu" "${pkgdir}/usr/bin/pixivbiu"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
