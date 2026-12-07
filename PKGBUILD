# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=b4n-bin
pkgver=1.5.0
pkgrel=1
pkgdesc="A terminal-based tool for browsing Kubernetes resources"
arch=('x86_64' 'aarch64')
url="https://github.com/fioletoven/b4n"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/b4n-${pkgver}-x86_64-linux.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/b4n-${pkgver}-aarch64-linux.tar.gz")
sha256sums_x86_64=('aac6b0617087e96575d2b96ebdd39f82b4ecb0d5f801bedfc67f6f58ecc7f294')
sha256sums_aarch64=('3a1cb08a2bf2f9ceb2ac9a159cfda37ec9b3b0ec515637659e3331537c9aff4f')

package() {
  install -Dm755 "b4n" "${pkgdir}/usr/bin/b4n"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
