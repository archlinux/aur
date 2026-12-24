# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-tincan-bin
pkgver=0.37.0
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
sha256sums_x86_64=('b151551220e8f781c1b9543f8d684d2f787c39d42909a9f8fbf4967d678a27e5')
sha256sums_aarch64=('ffb86674177d2d111501a07c6b1f7a0143f01eb0bc52893cd09a587540bbdfd7')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/tincan"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
