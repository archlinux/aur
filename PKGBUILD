# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dopbase-bin
pkgver=0.2.3
pkgrel=1
pkgdesc="Lightweight self-hosted secrets manager in a single file"
arch=('x86_64' 'aarch64')
url="https://github.com/dopbase/dopbase"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dopbase_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dopbase_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('646fa14aabcc35badbb4548cc65c951a3b81230456c89c89b85be57fcdae3d5c')
sha256sums_aarch64=('d1da0fbca71ec3ce4509bcbd8bfe39a3ec701ac9e15bc37d1c7cec4983db7c84')

package() {
  install -Dm755 "dopbase" "${pkgdir}/usr/bin/dopbase"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
