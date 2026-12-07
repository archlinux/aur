pkgname=tomodoro-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Offline Pomodoro timer with task tracking and focus sounds (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/skorotkiewicz/tomodoro'
license=('MIT')
depends=('alsa-lib' 'fontconfig' 'gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('notification-daemon: desktop alerts for completed intervals')
provides=("tomodoro=$pkgver")
conflicts=('tomodoro')
options=('!strip' '!debug')
source=('LICENSE' 'com.tomodoro.desktop.desktop' 'com.tomodoro.desktop.svg')
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/tomodoro-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/tomodoro-linux-arm64.tar.gz")
sha256sums=('0fff82564c6bf668d228e798e55909cc678362f721ebe6d0ac87d9652c7687e1'
            'e8680067cff323f7f91ccb67165992129d746a6cb8121b959f283db37b0f6666'
            'ea9ca5206cb7a8986b01b3510aec6dfd46eea647c0706dd9e3002826c990736a')
sha256sums_x86_64=('e425dac176e2dfb27737a15a84a9a41dee882a2c03c29a0bd365fa78e395fe5c')
sha256sums_aarch64=('c0347740ab034198c5f483c935adfa5c0f6c101f05fe8e0ae4d32c39c53e72be')

package() {
  install -Dm755 "$srcdir/tomodoro" "$pkgdir/usr/bin/tomodoro"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/com.tomodoro.desktop.desktop" "$pkgdir/usr/share/applications/com.tomodoro.desktop.desktop"
  install -Dm644 "$srcdir/com.tomodoro.desktop.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.tomodoro.desktop.svg"
}
