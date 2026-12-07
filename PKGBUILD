# Maintainer: faceless33
pkgname=cranshot-bin
pkgver=1.0.2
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
sha256sums=('494445af2de6a8ae29beaf54418d47a1fe7e7862eb5a62a69f21ed0eb392d1e6')

package() {
  cd "cranshot-$pkgver-x86_64-linux"
  install -Dm755 cranshot "$pkgdir/usr/bin/cranshot"
  install -d "$pkgdir/usr/share/cranshot"
  cp -r models "$pkgdir/usr/share/cranshot/models"
  install -Dm644 cranshot.desktop "$pkgdir/usr/share/applications/cranshot.desktop"
  install -Dm644 cranshot.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/cranshot.png"
  install -Dm644 THIRD_PARTY_NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.txt"
}
