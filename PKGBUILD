# Maintainer: zevaryx <zevaryx@gmail.com>
pkgname=rettui-bin
pkgver=2.1.1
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
sha256sums_x86_64=('ee288ffbd13d30aa6efbad351d04701d136a36cbab8fc08de668d5edd8538986')
sha256sums_aarch64=('31881ee197d5ace49c414620f6344d3c0fb890a36169e115589ad8581d930a2f')

package() {
  cd "rettui-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 rettui "$pkgdir/usr/bin/rettui"
  install -Dm644 README.md "$pkgdir/usr/share/doc/rettui/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/rettui/LICENSE"
}
