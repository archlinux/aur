# Maintainer: zevaryx <zevaryx@gmail.com>
pkgname=rettui-bin
pkgver=2.1.2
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
sha256sums_x86_64=('6365c5adcfbfb0ed4b27c14a9de9e5c82fee2aca6def5c5b8c8fc43dcabe3382')
sha256sums_aarch64=('81ecaf5e0e6d867d060dc40983678bf32261df090bc770b92b3ab24807cce771')

package() {
  cd "rettui-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 rettui "$pkgdir/usr/bin/rettui"
  install -Dm644 README.md "$pkgdir/usr/share/doc/rettui/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/rettui/LICENSE"
}
