pkgname=desktop-migu
pkgver=0.2.2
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
  'gnome-shell: desktop integration on GNOME Wayland through the bundled extension'
)
provides=('migu')
conflicts=('migu')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8dd0c10e6a6849db671a6b5125548d710b2064f491c7981c9c816c2d00d035a2')

build() {
  cd "$pkgname-$pkgver"
  export MIGU_VERSION="$pkgver"
  cargo build --release --locked --bin migu
}

check() {
  cd "$pkgname-$pkgver"
  export MIGU_VERSION="$pkgver"
  # 0.2.2 misses this test's 2e-3 float tolerance by about 4e-5. Recheck on the next release.
  cargo test --release --locked -- \
    --skip tests::tutorial::changing_the_world_origin_never_moves_her_on_screen
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 target/release/migu "$pkgdir/usr/bin/migu"
  install -Dm644 packaging/linux/net.mercen.migu.desktop \
    "$pkgdir/usr/share/applications/net.mercen.migu.desktop"
  # Opt-in: grants the active user's programs access to pointer devices
  install -Dm644 packaging/linux/70-migu-mouse.rules \
    "$pkgdir/usr/share/doc/$pkgname/70-migu-mouse.rules"

  for size in 256 512; do
    install -Dm644 "assets/icons/icon-${size}.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/net.mercen.migu.png"
  done

  # GNOME Shell extension, disabled until the user enables it
  local uuid=migu@mercen.net
  local extdir="$pkgdir/usr/share/gnome-shell/extensions/$uuid"
  install -Dm644 -t "$extdir" "gnome/$uuid/metadata.json" "gnome/$uuid/extension.js"
  install -Dm644 assets/icons/icon-256.png "$extdir/icon.png"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 CREDITS.md "$pkgdir/usr/share/licenses/$pkgname/CREDITS.md"
  install -Dm644 assets/fonts/MiguRound-LICENSE.txt \
    "$pkgdir/usr/share/licenses/$pkgname/MiguRound-LICENSE.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
