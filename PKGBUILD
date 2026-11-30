pkgname=xerabora-bin
pkgver=2.3.0
pkgrel=1
pkgdesc="Desktop RetroAchievements client with live tracking for a real PlayStation 2 through a patched Open PS2 Loader - prebuilt binary with Discord support"
arch=('x86_64' 'aarch64')
url="https://github.com/hacan359/xerabora"
license=('MIT')
depends=('curl' 'hicolor-icon-theme')
optdepends=('xdg-utils: open the interface in the default browser'
            'libpulse: notification sounds through paplay'
            'alsa-utils: notification sounds through aplay'
            'pipewire: notification sounds through pw-play'
            'discord: rich presense support')
provides=('xerabora')
conflicts=('xerabora')
source=("LICENSE::https://raw.githubusercontent.com/hacan359/xerabora/v$pkgver/client/LICENSE"
        "icon.png::https://raw.githubusercontent.com/hacan359/xerabora/v$pkgver/docs/icon.png"
        "xerabora.service"
        "xerabora.desktop")
source_x86_64=("xerabora-$pkgver-x86_64::https://github.com/hacan359/xerabora/releases/download/v$pkgver/xerabora-linux-x86_64")
source_aarch64=("xerabora-$pkgver-aarch64::https://github.com/hacan359/xerabora/releases/download/v$pkgver/xerabora-linux-aarch64")
sha256sums=('083892fe5ef652a4f3b07aee1383272f9f4d03d518072dc9c85774fcd37658e3'
            '10de7bef918e0f28c1d279f891bd7fb5ca8846a537570a881ca9c7c1a1f2ae95'
            '10893d77fcac28ab2e90729d7fd22e652cb24669bed101f67d95ed7a9a492772'
            'de1f8e91560ee89b6ed3e259fbd1119cbab9daccf10c543e2078fbb6637ad673')
sha256sums_x86_64=('53b9437f8d751ab893bcdb6a947835e9040e30b4cf489aabb4073a75062c332d')
sha256sums_aarch64=('c3402d16f05bcc9ad6ab996a406812b22b6e43c03ca9ac05fe068db35d8fdb4a')

package() {
  install -Dm755 "$srcdir/xerabora-$pkgver-$CARCH" "$pkgdir/usr/bin/xerabora"
  install -Dm644 "$srcdir/xerabora.service" "$pkgdir/usr/lib/systemd/user/xerabora.service"
  install -Dm644 "$srcdir/xerabora.desktop" "$pkgdir/usr/share/applications/xerabora.desktop"
  install -Dm644 "$srcdir/icon.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/xerabora.png"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
