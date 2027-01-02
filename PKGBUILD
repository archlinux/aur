# Maintainer: 0x90shell
pkgname=gamepad-osk-bin
pkgver=3.0.1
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
sha256sums=('a332e5e54334bff68952efec87f8ff9a68e9e12730224615f9c2cfb271e53855'
            '72af0f476e6a22f39bc1d5aaa7fde1372d04b682c24f1d7bfc29bbb7653b3fd6')

package() {
  install -Dm755 "gamepad-osk-${pkgver}.bin" "$pkgdir/usr/bin/gamepad-osk"

  cd "gamepad-osk-${pkgver}"
  install -Dm644 config.example "$pkgdir/usr/share/gamepad-osk/config"
  install -Dm644 gamepad-osk.service "$pkgdir/usr/lib/systemd/user/gamepad-osk.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 gamepad-osk.1 "$pkgdir/usr/share/man/man1/gamepad-osk.1"
  # Up to 3.0.0 the rule also opened the keyboards to every program
  if grep -q '^KERNEL=="event' gamepad-osk.udev; then
    error "this source has the old udev rule"
    return 1
  fi
  install -Dm644 gamepad-osk.udev "$pkgdir/usr/lib/udev/rules.d/70-gamepad-osk.rules"
}
