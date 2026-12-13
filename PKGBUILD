# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wait4it-bin
pkgver=17.1.3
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
sha256sums_x86_64=('d23799c03b1f8cf1ec8fcd3a90ba604a24772d8eee1277fdcbde747dbaa470f8')
sha256sums_aarch64=('7c12f80d8867f6d90664b78e6f38cace5f2baf30d4f15277bb0538fd92a9b7af')

package() {
  install -Dm755 "wait4it" "${pkgdir}/usr/bin/wait4it"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
