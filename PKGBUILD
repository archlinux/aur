# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo
pkgver=0.7.0
pkgrel=1
pkgdesc='Local-first task and workflow manager with terminal and desktop interfaces'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'systemd' 'libxkbcommon' 'libxkbcommon-x11' 'fontconfig'
         'freetype2' 'noto-fonts' 'noto-fonts-cjk' 'wayland' 'libxcb' 'libx11'
         'vulkan-icd-loader' 'vulkan-driver')
makedepends=('cargo')
# GCC LTO objects from bundled SQLite cannot be linked by Rust's LLD.
options=('!lto')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/mcbtodo-$pkgver-source.tar.gz")
sha256sums=('1f292d6f21e6c4e41f13f0a9c1708c02fabc580a3e2eef1ac88358a3ff2f8f05')

build() {
  cd "$srcdir/mcbtodo-$pkgver"

  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir/mcbtodo-$pkgver=/usr/src/mcbtodo-$pkgver"
  cargo build --locked --release --target-dir target -p mcbtodo --bin mcbtodo

  cargo build --locked --release --manifest-path desktop/Cargo.toml \
    --target-dir "$PWD/target" --bin mcbtodo-desktop
}

check() {
  cd "$srcdir/mcbtodo-$pkgver/target/release"
  [[ $(./mcbtodo --version) == "mcbtodo $pkgver" ]]
  [[ $(./mcbtodo-desktop --version) == "mcbtodo-desktop $pkgver" ]]
  ./mcbtodo serve --help >/dev/null
}

package() {
  cd "$srcdir/mcbtodo-$pkgver"

  install -Dm755 target/release/mcbtodo "$pkgdir/usr/bin/mcbtodo"

  install -Dm755 target/release/mcbtodo-desktop "$pkgdir/usr/bin/mcbtodo-desktop"
  install -Dm644 distro/desktop/mcbtodo.desktop \
    "$pkgdir/usr/share/applications/mcbtodo.desktop"
  install -Dm644 crates/platform/assets/mcbtodo-daemon.service \
    "$pkgdir/usr/lib/systemd/user/mcbtodo-daemon.service"
  install -d "$pkgdir/usr/share/doc/mcbtodo"
  printf '%s\n' "$pkgver" > "$pkgdir/usr/share/doc/mcbtodo/version"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 docs/third-party-notices.md "$pkgdir/usr/share/licenses/$pkgname/third-party-notices.md"
}
