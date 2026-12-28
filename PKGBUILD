# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=slasha-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Self-hosted PaaS in a single binary that runs on any server"
arch=('x86_64' 'aarch64')
url="https://github.com/slashacom/slasha"
license=('MIT')
depends=('glibc' 'libgcc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/slashacom/slasha/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/slasha-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/slasha-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('67de0ab8847012e9ce62d52a651e155dc7a6065895404eaef3621ab3c77aaebc')
sha256sums_x86_64=('f636ec68d047c2c9f77ef35a3d73d0ff009ae8aafe43ad69fcdfa560cec61783')
sha256sums_aarch64=('c8fc17f8b298c18148f31c7c7c4ac5132f1ece81aa8a945d58f2782d95e7be1c')

package() {
  install -Dm755 "slasha" "${pkgdir}/usr/bin/slasha"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
