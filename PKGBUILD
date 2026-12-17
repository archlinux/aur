# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nonograph-bin
pkgver=0.5.10
pkgrel=1
pkgdesc="Minimalist anonymous publishing tool"
arch=('x86_64' 'aarch64')
url="https://github.com/du82/nonograph"
license=('Unlicense')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nonograph-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nonograph-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('06ad2240cbff6d7082181aeed8b9d4ea5d1f48a218c366bbb190ee86f020c867')
sha256sums_aarch64=('fb6844ae7e71f10e0f616a37b6f0c632f213c1f8244658115f7c88984f88eb33')

package() {
  install -Dm755 "./nonograph" "${pkgdir}/usr/bin/nonograph"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
