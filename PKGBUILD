# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=floema
pkgver=1.0.6
pkgrel=2
pkgdesc="Terminal emulator for Linux where every command is a living capsule, a Genoma app in Bioma's style"
arch=('any')
url="https://github.com/AkusenArcade/Floema"
license=('MIT')
# genoma runs the pty, the emulation and the grid; JetBrains Mono is the
# grid's font when the desktop's theme file names none.
depends=('genoma>=0.1.65' 'genoma<2' 'hicolor-icon-theme' 'fontconfig' 'ttf-jetbrains-mono')
optdepends=('xdg-terminal-exec: Floema as the desktop'"'"'s terminal, switched in its settings'
            'libnotify: commands that end unseen, told')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('fe539491a5cf69b2e9fc099cb8189e5db355d72dd38951b03e5d0092045a3fe4')

package() {
  cd "Floema-$pkgver"
  install -dm755 "$pkgdir/usr/share/floema"
  cp -r genoma/. "$pkgdir/usr/share/floema/"
  install -Dm755 floema                       "$pkgdir/usr/bin/floema"
  install -Dm644 dev.akusen.floema.desktop    "$pkgdir/usr/share/applications/dev.akusen.floema.desktop"
  install -Dm644 assets/floema.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.floema.svg"
  install -Dm644 LICENSE                      "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
