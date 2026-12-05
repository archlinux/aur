# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=awsesh-bin
_pkgname=awsesh
pkgver=1.6.1
pkgrel=1
pkgdesc="Terminal manager for AWS SSO sessions, accounts and credentials"
arch=('x86_64' 'aarch64')
url="https://github.com/elva-labs/awsesh"
license=('MIT')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/elva-labs/awsesh/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/awsesh-linux-x64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/awsesh-linux-arm64.tar.gz")
sha256sums=('0be1c777e43204842472a3093244c6262df370600aa0eed7b2a60d3137b653bc')
sha256sums_x86_64=('22a7f904c0d1f740ca1638201e992becab740f605e4c5c5e3b8cefac5536bcc1')
sha256sums_aarch64=('1fff3bedbb448f69dd44dd9ae3c04e2ade93ef7346a263fff92e01d5771c5c91')

package() {
  install -Dm755 awsesh -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
