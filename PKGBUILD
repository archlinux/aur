# Maintainer: maxischmaxi <max@jeschek.dev>
# Written by .github/workflows/release.yml, 0.1.1 and dafb1983749dc14a02670dc0050a8990f71a028fc0f18e52a6779ad4e69d822a are filled in there.
pkgname=max-game-editor-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Game engine and editor on top of Bevy"
arch=('x86_64')
url="https://github.com/maxischmaxi/max-game-editor"
license=('GPL-3.0-or-later' 'MPL-2.0')
depends=('alsa-lib' 'systemd-libs' 'libxkbcommon' 'wayland' 'vulkan-icd-loader' 'gcc-libs' 'glibc')
optdepends=('rust: build and play the game crate of a project'
            'xdg-desktop-portal: file dialogs')
provides=('max-game-editor')
conflicts=('max-game-editor')
source=("$url/releases/download/v$pkgver/max-game-editor-$pkgver-linux-x86_64.tar.gz")
sha256sums=('dafb1983749dc14a02670dc0050a8990f71a028fc0f18e52a6779ad4e69d822a')

package() {
  cd "max-game-editor-$pkgver-linux-x86_64"
  install -Dm755 mge_editor "$pkgdir/usr/bin/mge_editor"
  ln -s mge_editor "$pkgdir/usr/bin/max-game-editor"
  install -Dm644 max-game-editor.desktop "$pkgdir/usr/share/applications/max-game-editor.desktop"
  install -Dm644 icon.png "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/max-game-editor.png"
  install -Dm644 LICENSE-GPL "$pkgdir/usr/share/licenses/$pkgname/LICENSE-GPL"
  install -Dm644 LICENSE-MPL "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MPL"
}
