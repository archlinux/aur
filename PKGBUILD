# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ssmctl-bin
pkgver=2.5.1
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
sha256sums_x86_64=('e4a61651778f3abbf9da85c177ed4e69a2b0b60d43badf1dff9dea7bb9c22c05')
sha256sums_aarch64=('dcfd681751d363def6d6ec456ccf268c154a97f81213f5f183ecf2040cb8e52b')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ssmctl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
