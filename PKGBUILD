# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kwant-bin
_pkgname=kwant
pkgver=0.12.22
pkgrel=1
pkgdesc="Self-hosted team of AI bots with shared chats, scheduled tasks and a mission board (server and CLI)"
arch=('x86_64' 'aarch64')
url="https://github.com/alexsergivan/kwant"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/mac-v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/alexsergivan/kwant/mac-v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kwnt-linux-x86_64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kwnt-linux-aarch64.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('06c6703dcb6e1a946b48dfbf55f062f0dcc7ecab7e97e31ec0930b385628f47c')
sha256sums_aarch64=('a841d2a5014cc84c535955239fe6c76e57f3604e92e6919b1ca28c9ed1d9ab8e')

package() {
  install -Dm755 kwnt -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
