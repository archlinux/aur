# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=awsesh-bin
_pkgname=awsesh
pkgver=1.6.2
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
sha256sums_x86_64=('c0b196af9a340dfef1d26e7f0b36eb912dfb7bdd5e8a8ec66dfacaac4dd15fba')
sha256sums_aarch64=('b8da980f2b73993579145fc2d57d5eebac8a907648fc20ae12f50e8068db0597')

package() {
  install -Dm755 awsesh -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
