# Maintainer: zevaryx <zevaryx@gmail.com>
pkgname=rettui-desktop-bin
pkgver=2.2.0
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
sha256sums_x86_64=('4ee69d9cbe88a7ce731c87d723c22fcc54eb348caca87c31905c853115afa09a')
sha256sums_aarch64=('b196c7170ad92a0ebd77972fac59fbbbc9c5550419b81e654bc482908ee1c501')

package() {
  cd "rettui-desktop-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 rettui-desktop "$pkgdir/usr/bin/rettui-desktop"
  install -Dm644 rettui-desktop.desktop "$pkgdir/usr/share/applications/rettui-desktop.desktop"
  install -Dm644 rettui-desktop.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/rettui-desktop.png"
  install -Dm644 README.md "$pkgdir/usr/share/doc/rettui-desktop/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/rettui-desktop/LICENSE"
}
