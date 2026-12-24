pkgname=desktop-migu
pkgver=0.2.1
pkgrel=1
pkgdesc="Interactive 3D desktop pet"
arch=('x86_64' 'aarch64')
url="https://github.com/mercen-lee/desktop-migu"
license=('MIT' 'OFL-1.1')
depends=('alsa-lib' 'libx11' 'libxkbcommon' 'wayland' 'vulkan-icd-loader')
makedepends=('cargo' 'pkgconf')
optdepends=(
  'mesa: OpenGL fallback and software Vulkan'
  'pipewire-audio: PipeWire ALSA support'
)
provides=('migu')
conflicts=('migu')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('168f7db9b6d7723ce46df103aa3bb24d016a43b6b4532ef88ff4c635d9e4b319')

build() {
  cd "$pkgname-$pkgver"
  export MIGU_VERSION="$pkgver"
  cargo build --release --locked --bin migu
}

check() {
  cd "$pkgname-$pkgver"
  export MIGU_VERSION="$pkgver"
  cargo test --release --locked
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/migu "$pkgdir/usr/bin/migu"
  install -Dm644 packaging/linux/net.mercen.migu.desktop \
    "$pkgdir/usr/share/applications/net.mercen.migu.desktop"
  install -Dm644 packaging/linux/70-migu-mouse.rules \
    "$pkgdir/usr/lib/udev/rules.d/70-migu-mouse.rules"

  for size in 256 512; do
    install -Dm644 "assets/icons/icon-${size}.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/net.mercen.migu.png"
  done

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 CREDITS.md "$pkgdir/usr/share/licenses/$pkgname/CREDITS.md"
  install -Dm644 assets/fonts/MiguRound-LICENSE.txt \
    "$pkgdir/usr/share/licenses/$pkgname/MiguRound-LICENSE.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
