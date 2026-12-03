# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-tincan-bin
pkgver=0.36.0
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
sha256sums_x86_64=('06c52ce66c323cd9ad67035865a82c349f6ad6d7ab7a1d4e876ac983a8177018')
sha256sums_aarch64=('04c36c906082e8ef2210138125481d17739fad94b1baec7c0f15549194309b36')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/tincan"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
