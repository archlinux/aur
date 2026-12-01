# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tresor-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Terminal interface for HashiCorp Vault and OpenBao"
arch=('x86_64' 'aarch64')
url="https://github.com/tresortui/tresor"
license=('Apache-2.0 OR MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE-APACHE::https://raw.githubusercontent.com/tresortui/tresor/v${pkgver}/LICENSE-APACHE"
        "${pkgname}-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/tresortui/tresor/v${pkgver}/LICENSE-MIT")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tresor-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tresor-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
            '2a55e180829b1ce6df32a09c0c6d6179f5e513b8dbd1e0dcc466a2724a409c34')
sha256sums_x86_64=('2c331fbe72f2f2f0d84a9c8a0f1c3f08cd295f6e912ffc34019e8828b0d8a5b4')
sha256sums_aarch64=('28a33688f7f94ceec593a04ffee1c75d49c5bbc3d0686ae204de47d8a81f2a00')

package() {
  install -Dm755 "tresor-${CARCH}-unknown-linux-gnu" "${pkgdir}/usr/bin/tresor"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
}
