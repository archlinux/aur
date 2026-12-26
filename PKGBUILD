# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dopbase-bin
pkgver=0.2.6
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
sha256sums_x86_64=('4c49f67d63336a50e8f2dca2ffa0a7b64c1bd9595dc30a65710974ba670e4857')
sha256sums_aarch64=('25d1d975a351825fbe99ed7abc6eab6fb627eff406481046923e9d8ab1a2df16')

package() {
  install -Dm755 "dopbase" "${pkgdir}/usr/bin/dopbase"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
