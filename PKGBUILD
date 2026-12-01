# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=outl-bin
pkgver=0.13.9
pkgrel=1
pkgdesc="Local-first outliner"
arch=('x86_64' 'aarch64')
url="https://github.com/outlmd/outl"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/outl-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/outl-linux-arm64.tar.gz")
sha256sums_x86_64=('9faf688476c687dcc9829cca2f2f966e57fad22cd2c09e62a90ec2173e8353a2')
sha256sums_aarch64=('5815c757d830f69f67e8c45449c369346c5d6698361a2293f2990f76177a63ec')

package() {
  install -Dm755 "outl" "${pkgdir}/usr/bin/outl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
