# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bird-lg-go-bin
pkgver=1.5.0
pkgrel=1
pkgdesc="BIRD looking glass"
arch=('x86_64' 'aarch64')
url="https://github.com/xddxdd/bird-lg-go"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/xddxdd/bird-lg-go/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bird-lg-go-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bird-lg-go-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('66b504a90afb3dc19bb30e5838ea669fd07455ca7ef80c540efb573da4876630')
sha256sums_aarch64=('caba9af8a30eb50b9553cc05becbfb403ac6dfa7f4ddbda274a94ee666916cfb')

package() {
  install -Dm755 "bird-lg-go" "${pkgdir}/usr/bin/bird-lg-go"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
