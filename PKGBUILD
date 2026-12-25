# Maintainer: horizzon3507 <148660626+horizzon3507@users.noreply.github.com>
# Unofficial, volunteer-maintained packaging of upstream Revin releases.
# Upstream: https://github.com/HaydernCenterpoint/Revin

pkgname=revin-bin
pkgver=0.2.9
pkgrel=1
pkgdesc='Native desktop app for coding agents, an unofficial Devin client (prebuilt binary)'
arch=('x86_64')
url='https://github.com/HaydernCenterpoint/Revin'
license=('GPL-3.0-only')
depends=(
  'curl'
  'git'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'openssl-3'
  'xdg-utils'
)
optdepends=(
  'vulkan-driver: hardware-accelerated rendering'
  'vulkan-icd-loader: hardware-accelerated rendering'
  'libnotify: desktop notifications'
  'org.freedesktop.secrets: remember the Devin Cloud sign-in'
  'espeak-ng: text-to-speech'
  'speech-dispatcher: alternative text-to-speech'
)
provides=("revin=$pkgver")
conflicts=('revin')
options=('!strip' '!debug')
source=("revin-$pkgver-linux-$CARCH.tar.gz::$url/releases/download/v$pkgver/Revin-Linux.tar.gz")
sha256sums=('43626618961e14255853838b42b8edbcf511545b19f1125e6c3554c41a9f4ce3')

package() {
  install -Dm755 revin "$pkgdir/usr/bin/revin"
  install -Dm644 revin.desktop "$pkgdir/usr/share/applications/revin.desktop"
  install -Dm644 revin.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/revin.png"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-*.txt
}
