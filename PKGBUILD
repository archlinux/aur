# Maintainer: zevaryx <zevaryx@gmail.com>
pkgname=rettui-desktop-bin
pkgver=2.1.1
pkgrel=1
pkgdesc="Reticulum client in a window of its own (rettui's web UI): LXMF messaging, NomadNet browsing and hosting, and RRC chat"
arch=('x86_64' 'aarch64')
url="https://github.com/rettui-dev/rettui"
license=('LicenseRef-Reticulum')
depends=('glibc' 'gcc-libs' 'gtk3' 'webkit2gtk-4.1' 'libayatana-appindicator')
provides=('rettui-desktop')
conflicts=('rettui-desktop')
source_x86_64=("https://github.com/rettui-dev/rettui/releases/download/v${pkgver}/rettui-desktop-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("https://github.com/rettui-dev/rettui/releases/download/v${pkgver}/rettui-desktop-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('8184ded79ffbcfa82043e25df24f1c9d9d976c9316411c674737cdf5758b8368')
sha256sums_aarch64=('dff076e37935e3bba921fc83e9a4207f4bfa40a8b5a8d7c4d31b886c02a395a0')

package() {
  cd "rettui-desktop-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 rettui-desktop "$pkgdir/usr/bin/rettui-desktop"
  install -Dm644 rettui-desktop.desktop "$pkgdir/usr/share/applications/rettui-desktop.desktop"
  install -Dm644 rettui-desktop.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/rettui-desktop.png"
  install -Dm644 README.md "$pkgdir/usr/share/doc/rettui-desktop/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/rettui-desktop/LICENSE"
}
