# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ssmctl-bin
pkgver=2.5.0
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
sha256sums_x86_64=('bfa6dbcc37e3c7a27872144f2a5f44bb262bce2972b4e9dc682a4e7d8f0c3352')
sha256sums_aarch64=('49f78c2df60a4458929a4525c1263f3924d2b2747134fe830c170e1b00198413')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ssmctl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
