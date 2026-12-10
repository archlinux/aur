# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hookdeck-cli-bin
pkgver=3.3.0
pkgrel=1
pkgdesc="Forward webhooks to localhost and manage Hookdeck Event Gateway resources"
arch=('x86_64' 'aarch64')
url="https://github.com/hookdeck/hookdeck-cli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/hookdeck_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/hookdeck_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ce4788d2a5d20a5781b7fc97a38e55578d6e8cde2a9117aae0b19a1506d3528f')
sha256sums_aarch64=('daa427aef5187b3bdcb3d4d6d738ff397b818164bbf761058bf6be856f16523c')

package() {
  install -Dm755 "hookdeck" "${pkgdir}/usr/bin/hookdeck"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
