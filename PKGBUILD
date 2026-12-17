# Maintainer: Henriklmao
pkgname=display-tui-bin
pkgver=0.9.8
pkgrel=2
pkgdesc="Minimalistic Hyprland monitor configuration TUI (pre-built binary)"
arch=('x86_64')
url="https://github.com/Henriklmao/display-tui"
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs')
provides=('display-tui')
conflicts=('display-tui' 'display-tui-git')
options=('!strip' '!lto')
source=(
  "display-tui-v0.9.8-2-x86_64-linux-gnu::https://github.com/Henriklmao/display-tui/releases/download/v0.9.8-2/display-tui-v0.9.8-2-x86_64-linux-gnu"
  "https://raw.githubusercontent.com/Henriklmao/display-tui/v0.9.8-2/assets/display-tui.desktop"
  "https://raw.githubusercontent.com/Henriklmao/display-tui/v0.9.8-2/assets/desktop-icon.png"
)
sha256sums=(
  '5083610d6645946873844229a11ac02edc6b5a1b1867d65b383b0349a6a76635'
  '97ae3da9e1c0b505846c33615e6c3808cf021e0f28cbda3d9aafa4140d863034'
  '928f22dd38c67efd985d53fa73c73b490b06625bf99e35c6fd434f8e7d9aad52'
)

package() {
  install -Dm755 "display-tui-v0.9.8-2-x86_64-linux-gnu" "${pkgdir}/usr/bin/display-tui"
  install -Dm644 display-tui.desktop "${pkgdir}/usr/share/applications/display-tui.desktop"
  install -Dm644 desktop-icon.png "${pkgdir}/usr/share/pixmaps/display-tui.png"
}
