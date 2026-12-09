# Maintainer: faceless33
pkgname=cranshot-bin
pkgver=1.0.4
pkgrel=1
pkgdesc='Cut a part of the screen, keep it above your windows and translate its text'
arch=('x86_64')
url='https://cranshot.dmitrysamoylenko.in'
license=('Apache-2.0 OR MIT')
options=('!strip' '!debug')
depends=('glibc' 'gcc-libs' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'hicolor-icon-theme')
optdepends=('vulkan-driver: GPU rendering'
            'xdg-desktop-portal: screen capture and file dialogs on Wayland')
provides=('cranshot')
conflicts=('cranshot')
source=("https://cranshot.dmitrysamoylenko.in/download/cranshot-$pkgver-x86_64-linux.tar.gz")
sha256sums=('5f0de86cf8e7dcb985a329b782e7ef55f9cdb8109343f0ccc6e247c87b3e1ea6')

package() {
  cd "cranshot-$pkgver-x86_64-linux"
  install -Dm755 cranshot "$pkgdir/usr/bin/cranshot"
  install -d "$pkgdir/usr/share/cranshot"
  cp -r models "$pkgdir/usr/share/cranshot/models"
  install -Dm644 cranshot.desktop "$pkgdir/usr/share/applications/cranshot.desktop"
  install -Dm644 cranshot.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/cranshot.png"
  install -Dm644 THIRD_PARTY_NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.txt"
}
