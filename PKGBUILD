# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wacrawl-bin
pkgver=0.5.3
pkgrel=1
pkgdesc="Archive and search your WhatsApp history locally"
arch=('x86_64' 'aarch64')
url="https://github.com/openclaw/wacrawl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wacrawl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wacrawl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('697dfbf8e2e4303c0e450a5dc68ed7550da92dab746d2efdbb0c7b1201ddfbc8')
sha256sums_aarch64=('d00d91a0fd1b0fac2e1061b6da65f7b6b655dbc8ab54210ad83fef24b6330fae')

package() {
  install -Dm755 "./wacrawl" "${pkgdir}/usr/bin/wacrawl"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
