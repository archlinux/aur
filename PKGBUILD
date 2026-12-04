# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gztool-bin
pkgver=1.8.2
pkgrel=1
pkgdesc="Extract random-positioned data from gzip files without penalty, including gzip tailing like 'tail -f'"
arch=('x86_64' 'aarch64')
url="https://github.com/circulosmeos/gztool"
license=('Zlib')
depends=('glibc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
# Upstream states the Zlib license terms in its README; there is no separate license file.
source=("${pkgname}-${pkgver}-README.md::https://raw.githubusercontent.com/circulosmeos/gztool/v${pkgver}/README.md")
sha256sums=('3adfc1686cd9317c0c9faedfb3285424299ad5310bc808bc47f31803d7ed6ee7')
sha256sums_x86_64=('fa77fa7d0cc4314d33d4dd61784c05b511499dc8995157c9c75fd2510e1789e7')
sha256sums_aarch64=('a8d8d96a0fb448895b5576a1dd6768198b56de9bc68c288c7156ee50acadba59')
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/gztool-linux.x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/gztool-linux.aarch64")

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/gztool"
  install -Dm644 "${pkgname}-${pkgver}-README.md" "${pkgdir}/usr/share/licenses/${pkgname}/README.md"
}
