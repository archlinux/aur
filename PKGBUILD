# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=b4n-bin
pkgver=1.6.0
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
sha256sums_x86_64=('724876f9328e0d2477a76ec985b590c8b99ae53fee6882c213837f725899dd1f')
sha256sums_aarch64=('b630a7f12e238b3af524fee2c7a9627b567a9b0870bc3e98fc2f6f0cf18df917')

package() {
  install -Dm755 "b4n" "${pkgdir}/usr/bin/b4n"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
