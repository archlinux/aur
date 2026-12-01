# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dnote-tui-bin
pkgver=0.5.10
pkgrel=1
pkgdesc="Terminal interface for Dnote"
arch=('x86_64' 'aarch64')
url="https://github.com/deepanchal/dnote-tui"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/deepanchal/dnote-tui/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dnote-tui-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dnote-tui-${pkgver}-linux-arm64.tar.gz")
sha256sums=('d86f88545e4b157971391a381494461203c18e11ec8fa09fcf461d0d92e62057')
sha256sums_x86_64=('0ce408e6d9383c86902a8a330439bb4bf6b56ba673a12e85b3785c2505e5bd75')
sha256sums_aarch64=('5401d201b7c7cebe29659641c36de82e5e3c881dbe03022798587c43fe12b27a')

package() {
  install -Dm755 "dnote-tui" "${pkgdir}/usr/bin/dnote-tui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
