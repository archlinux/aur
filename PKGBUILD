# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=substreams-bin
pkgver=1.28.0
pkgrel=1
pkgdesc="Blockchain streaming data engine based on Firehose"
arch=('x86_64' 'aarch64')
url="https://github.com/streamingfast/substreams"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/substreams_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/substreams_linux_arm64.tar.gz")
sha256sums_x86_64=('e888dba4ccbcf5c5353a9b5f93dd2d5f10ba262f79930628c1e3e91a777d4d88')
sha256sums_aarch64=('629208e5259051994ca732419622db3315f77cd6f38f1e309bce48354194a4f7')

package() {
  install -Dm755 "substreams" "${pkgdir}/usr/bin/substreams"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
