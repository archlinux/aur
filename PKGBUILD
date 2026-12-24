# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ssmctl-bin
pkgver=2.6.0
pkgrel=1
pkgdesc="CLI for AWS SSM sessions, remote commands, port forwarding and file transfer"
arch=('x86_64' 'aarch64')
url="https://github.com/rhysmcneill/ssmctl"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/rhysmcneill/ssmctl/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ssmctl-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/ssmctl-linux-arm64")
sha256sums=('3e384ecf6e1969a62c8459c8c0f9127384bc41aa66a9d92cdf909c7ef3461cd0')
sha256sums_x86_64=('ce847efd6221c17a1f6b303a51a2e289c2f221445c7279d7cba0f298c36957ce')
sha256sums_aarch64=('aa920fd29f971f7f5dedc4255fe054ee0f8fc8e9a2589b0d4d6ac22a2bf93077')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ssmctl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
