# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=prevail-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="eBPF verifier based on abstract interpretation"
arch=('x86_64')
url="https://github.com/vbpf/prevail"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/prevail-Linux-X64.tar.gz")
sha256sums_x86_64=('6b57bad2bb4a2a4a689eb3c844969c75f222a7f52caf8a96c68e49cd1f86451c')

package() {
  install -Dm755 "prevail" "${pkgdir}/usr/bin/prevail"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-Apache-2.0.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
