# Maintainer: zevaryx <zevaryx@gmail.com>
pkgname=rettui-bin
pkgver=2.3.0
pkgrel=1
pkgdesc="Reticulum client for the terminal and the browser: LXMF messaging, NomadNet browsing and hosting, and RRC chat"
arch=('x86_64' 'aarch64')
url="https://github.com/rettui-dev/rettui"
license=('LicenseRef-Reticulum')
depends=('glibc' 'gcc-libs')
provides=('rettui')
conflicts=('rettui')
source_x86_64=("https://github.com/rettui-dev/rettui/releases/download/v${pkgver}/rettui-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("https://github.com/rettui-dev/rettui/releases/download/v${pkgver}/rettui-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('1203f30f9190916066fcbe8521d24f96c0f28ca0036e555da9f1dcbf50270933')
sha256sums_aarch64=('c0ed397ca38e4275f01d611d2deb3e3b89be456fdd8b4df4dc3af4f6fb9da9fc')

package() {
  cd "rettui-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 rettui "$pkgdir/usr/bin/rettui"
  install -Dm644 README.md "$pkgdir/usr/share/doc/rettui/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/rettui/LICENSE"
}
