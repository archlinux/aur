# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kwant-bin
_pkgname=kwant
pkgver=0.12.35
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
sha256sums_x86_64=('19cbe8200821ec44011516936bffa43a2ea9ac4dd3a6cbf8d6866dcf8c018416')
sha256sums_aarch64=('9960e2ff2ec633e17e382b701e2b8b82eb72c25240de55415d43708b8fbbb592')

package() {
  install -Dm755 kwnt -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
