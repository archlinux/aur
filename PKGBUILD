# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cli-printing-press-bin
pkgver=4.36.2
pkgrel=1
pkgdesc="Every API has a secret identity"
arch=('x86_64' 'aarch64')
url="https://github.com/mvanhorn/cli-printing-press"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cli-printing-press_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cli-printing-press_linux_arm64.tar.gz")
sha256sums_x86_64=('ada83fc8636904520da38bba8d3e489f21215ada298ed6c7af47b1725023ea45')
sha256sums_aarch64=('7ea6970adf76f58854b017aa05cec3328f92b4a0f49edd2807c520431c54047e')

package() {
  install -Dm755 "cli-printing-press" "${pkgdir}/usr/bin/cli-printing-press"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
