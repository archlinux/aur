# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wait4it-bin
pkgver=17.1.5
pkgrel=1
pkgdesc="Wait until a port or service is ready"
arch=('x86_64' 'aarch64')
url="https://github.com/ph4r5h4d/wait4it"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wait4it-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wait4it-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('00456b203c81ae27c14971cf25c704164f70133ecd1d02473aeb14fb892c4a2b')
sha256sums_aarch64=('d9076fb578b281049d584b528ab67e4eae04b5778d2a3a7ba467f71e846b1ac5')

package() {
  install -Dm755 "wait4it" "${pkgdir}/usr/bin/wait4it"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
