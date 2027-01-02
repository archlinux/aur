# Maintainer: Xuepoo <xuepoofoter@gmail.com>
pkgname=agent-lx-music-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="A terminal-native music CLI replacing lx-music-desktop, powered by Agentic intelligence. (Pre-compiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/Xuepoo/agent-lx-music"
license=('MIT')
provides=('agent-lx-music')
conflicts=('agent-lx-music')
source=("LICENSE-0.5.0::https://raw.githubusercontent.com/Xuepoo/agent-lx-music/v0.5.0/LICENSE")
source_x86_64=("alx-linux-x86_64-0.5.0::https://github.com/Xuepoo/agent-lx-music/releases/download/v0.5.0/alx-linux-x86_64")
source_aarch64=("alx-linux-aarch64-0.5.0::https://github.com/Xuepoo/agent-lx-music/releases/download/v0.5.0/alx-linux-aarch64")
sha256sums=('51b96fe87205eedde58a4da8fda83a5d23df4c3dfc54e7af76ecf430f9e50201')
sha256sums_x86_64=('4bf48986efb3920b8d696f74a4144743780b827043b0e30fdad67aee104cb951')
sha256sums_aarch64=('c1e2a2390db3a6f7d5b0adf70eddc6bdb432a9580ba089cbf79b768f882bac03')

package() {
  install -Dm755 "$srcdir/alx-linux-$CARCH-0.5.0" "$pkgdir/usr/bin/alx"
  install -Dm644 "$srcdir/LICENSE-0.5.0" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
