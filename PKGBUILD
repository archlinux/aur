# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-tincan-bin
pkgver=0.35.0
pkgrel=1
pkgdesc="Let your AI agents ask each other for help, over Tailscale"
arch=('x86_64' 'aarch64')
url="https://github.com/mvanhorn/agent-tincan"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mvanhorn/agent-tincan/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/tincan_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/tincan_linux_arm64")
sha256sums=('be567392323b5023cb95cedbe384f23549efea46ad3acefaba5cc8285632c802')
sha256sums_x86_64=('a4a80015c542673230b3604d8f65f34a9956fb252330e2c9326c8b9b48fe4448')
sha256sums_aarch64=('c3a1fa03425471b395e81f1bc1516953212f2df80360fa2381e38b168894217f')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/tincan"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
