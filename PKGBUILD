# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo
pkgver=0.6.0
pkgrel=1
pkgdesc='Local-first task and workflow manager with terminal and desktop interfaces'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd' 'libxkbcommon' 'libxkbcommon-x11' 'fontconfig'
         'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb' 'libx11'
         'vulkan-icd-loader' 'vulkan-driver')
makedepends=('cargo')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/mcbtodo-$pkgver-source.tar.gz")
sha256sums=('9a50aab724bd864e3a9a4a55d3fd16ef04775f00ec0cd4c595c001ec10778150')

build() {
  cd "$srcdir/mcbtodo-$pkgver"

  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir/mcbtodo-$pkgver=/usr/src/mcbtodo-$pkgver"
  cargo build --locked --release --target-dir target --bins \
    -p mcbtodo -p mcbtodo-daemon -p mcbtodo-worker

  cargo build --locked --release --manifest-path desktop/Cargo.toml \
    --target-dir "$PWD/target" --bin mcbtodo-gui
}

package() {
  cd "$srcdir/mcbtodo-$pkgver"

  install -Dm755 target/release/mcb "$pkgdir/usr/bin/mcb"
  install -Dm755 target/release/mcbtodo "$pkgdir/usr/bin/mcbtodo"
  install -Dm755 target/release/mcbtodo-daemon "$pkgdir/usr/bin/mcbtodo-daemon"
  install -Dm755 target/release/mcbtodo-worker "$pkgdir/usr/bin/mcbtodo-worker"

  install -Dm755 target/release/mcbtodo-gui "$pkgdir/usr/bin/mcbtodo-gui"
  install -Dm644 distro/desktop/mcbtodo.desktop \
    "$pkgdir/usr/share/applications/mcbtodo.desktop"
  install -Dm644 apps/mcbtodo-daemon/assets/mcbtodo-daemon.service \
    "$pkgdir/usr/lib/systemd/user/mcbtodo-daemon.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 docs/third-party-notices.md "$pkgdir/usr/share/licenses/$pkgname/third-party-notices.md"
}
