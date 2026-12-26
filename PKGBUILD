# Maintainer: Ry2X <45420571+ry2x@users.noreply.github.com>

pkgname=hyprbind-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="A GUI to display Hyprland keybindings"
arch=('x86_64')
url="https://github.com/ry2x/HyprBind"
license=('MIT AND ISC')
depends=('glibc' 'libgcc' 'hyprland' 'libxkbcommon' 'wayland' 'libglvnd' 'fontconfig')
provides=('hyprbind')
conflicts=('hyprbind')
source_x86_64=("${url}/releases/download/v${pkgver}/hyprbind-v${pkgver}-x86_64-linux.tar.gz")
sha256sums_x86_64=('444f2a7df41675b6a3c9e5b9a8bcdcb41e5646b3d53daad175b9b01c1b0ec852')

package() {
  cd "hyprbind-v${pkgver}-x86_64-linux"
  install -Dm755 "hyprbind" "${pkgdir}/usr/bin/hyprbind"
  install -Dm644 "hyprbind.png" "${pkgdir}/usr/share/pixmaps/hyprbind.png"
  install -Dm644 "hyprbind.desktop" "${pkgdir}/usr/share/applications/hyprbind.desktop"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" licenses/LICENSE-*
}
