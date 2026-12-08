# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=udpz-bin
pkgver=0.1.5
pkgrel=1
pkgdesc="Speedy probe-based UDP service scanner"
arch=('x86_64' 'aarch64')
url="https://github.com/falconopsllc/udpz"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/udpz_v${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/udpz_v${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('c6aa3f3456922e8a196f23988c99bb96a0693f1827a4e0a1adb06c863277721e')
sha256sums_aarch64=('1b29679a3a1a37501c3d24801a3321844f3ec2cae21bb17d975310d727598ae4')

package() {
  install -Dm755 "udpz" "${pkgdir}/usr/bin/udpz"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
