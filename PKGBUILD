# Maintainer: Akusen <akudesyn@gmail.com>
pkgname=floema
pkgver=1.0.4
pkgrel=1
pkgdesc="Terminal emulator for Linux where every command is a living capsule, a Genoma app in Bioma's style"
arch=('any')
url="https://github.com/AkusenArcade/Floema"
license=('MIT')
# genoma runs the pty, the emulation and the grid; JetBrains Mono is the
# grid's font when the desktop's theme file names none.
depends=('genoma>=0.1.35' 'hicolor-icon-theme' 'fontconfig' 'ttf-jetbrains-mono')
optdepends=('xdg-terminal-exec: Floema as the desktop'"'"'s terminal, switched in its settings'
            'libnotify: commands that end unseen, told')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('eb018f4d0a1cb4c61e397a03ccc089fa42bf30004763aa8d67b54f7abfdce4c6')

package() {
  cd "Floema-$pkgver"
  install -dm755 "$pkgdir/usr/share/floema"
  cp -r genoma/. "$pkgdir/usr/share/floema/"
  install -Dm755 floema                       "$pkgdir/usr/bin/floema"
  install -Dm644 dev.akusen.floema.desktop    "$pkgdir/usr/share/applications/dev.akusen.floema.desktop"
  install -Dm644 assets/floema.svg            "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.akusen.floema.svg"
  install -Dm644 LICENSE                      "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
