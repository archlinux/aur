# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tomeshelf-bin
pkgver=2.77
pkgrel=1
pkgdesc="Audiobookshelf client for audiobooks and podcasts, with terminal and desktop apps"
arch=('x86_64' 'aarch64')
url="https://github.com/Tuareg0xFFFF/TomeShelf-PUB-"
license=('MIT')
depends=('curl' 'dbus' 'glib2' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libsecret' 'libstdc++' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'mpv' 'sqlite')
optdepends=('vulkan-driver: draw the desktop app on the GPU')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tomeshelf-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tomeshelf-${pkgver}-linux-aarch64.tar.gz")
sha256sums_x86_64=('7d7a87b2a6f37ef19c898bc6ca50b5f76461092b734ad5530e54b927c431890d')
sha256sums_aarch64=('f06b6441feabf17e71efc242f541a872b7f1057a18e33fc9ffbf72435b705697')

package() {
  cd "tomeshelf"
  install -Dm755 bin/tomeshelf-{cli,gui,tui} -t "${pkgdir}/usr/bin"
  install -Dm644 share/applications/*.desktop -t "${pkgdir}/usr/share/applications"
  install -dm755 "${pkgdir}/usr/share/icons"
  cp -r --no-preserve=ownership share/icons/hicolor "${pkgdir}/usr/share/icons/"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
