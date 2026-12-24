# Maintainer: Aarón Roque Fonseca <https://github.com/aaronroquefonseca>
pkgname=mywhisper-bin
pkgver=0.9.5
pkgrel=1
pkgdesc="Voice dictation with on-device transcription"
arch=('x86_64')
url="https://github.com/aaronroquefonseca/MyWhisper"
license=('MIT')
depends=('gtk4>=4.22' 'libadwaita>=1.5' 'gtk4-layer-shell' 'alsa-lib' 'hicolor-icon-theme' 'wl-clipboard' 'wtype' 'libpulse' 'ca-certificates')
optdepends=('gnome-keyring: Secret Service for encrypted settings' 'ydotool: optional paste backend (requires ydotoold)' 'xclip: optional X11 copy backend' 'xdotool: optional X11 paste backend')
provides=('mywhisper')
conflicts=('mywhisper')
install=mywhisper.install
source=("$url/releases/download/v${pkgver}/mywhisper-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('e817380f9aa1800d4b4a7b0e0566c9e0a676449e7594f668e069b90c620474fa')

package() {
  local stage="mywhisper-v${pkgver}-x86_64-unknown-linux-gnu"
  install -Dm755 "$stage/mywhisper" "$pkgdir/usr/bin/mywhisper"
  install -Dm644 "$stage/mywhisper.service" "$pkgdir/usr/lib/systemd/user/mywhisper.service"
  install -Dm644 "$stage/com.mywhisper.App.desktop" "$pkgdir/usr/share/applications/com.mywhisper.App.desktop"
  install -Dm644 "$stage/com.mywhisper.App.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.mywhisper.App.svg"
  install -Dm644 "$stage/com.mywhisper.App-symbolic.svg" "$pkgdir/usr/share/icons/hicolor/symbolic/apps/com.mywhisper.App-symbolic.svg"
  for notice in LICENSE THIRD_PARTY_NOTICES.txt THIRD_PARTY.json; do
    install -Dm644 "$stage/$notice" "$pkgdir/usr/share/licenses/$pkgname/$notice"
  done
}
