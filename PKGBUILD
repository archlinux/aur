# Maintainer: 0x90shell
pkgname=gamepad-osk-bin
pkgver=3.0.0
pkgrel=1
pkgdesc="Gamepad-controlled on-screen keyboard for Linux"
arch=('x86_64')
url="https://github.com/0x90shell/gamepad-osk"
license=('MIT')
depends=('sdl3' 'sdl3_ttf' 'wayland' 'libx11' 'ttf-promptfont')
provides=('gamepad-osk')
conflicts=('gamepad-osk' 'gamepad-osk-git')
install=gamepad-osk-bin.install
source=("gamepad-osk-${pkgver}.bin::${url}/releases/download/v${pkgver}/gamepad-osk"
        "${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c728bc467ae688979b95eac381f620412faf722d8cfa4528b797aab5b3b4feff'
            '6bb2f7e18096b1b0309ae244a881582d5d683628ae8c61e4836ee702f504fb83')

package() {
  install -Dm755 "gamepad-osk-${pkgver}.bin" "$pkgdir/usr/bin/gamepad-osk"

  cd "gamepad-osk-${pkgver}"
  install -Dm644 config.example "$pkgdir/usr/share/gamepad-osk/config"
  install -Dm644 gamepad-osk.service "$pkgdir/usr/lib/systemd/user/gamepad-osk.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 gamepad-osk.1 "$pkgdir/usr/share/man/man1/gamepad-osk.1"
  install -Dm644 gamepad-osk.udev "$pkgdir/usr/lib/udev/rules.d/80-gamepad-osk.rules"
}
