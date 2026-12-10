# Maintainer: Luka Dornhecker <luka at fnord dot tech>

pkgname=weft
pkgver=0.4.1
pkgrel=1
pkgdesc='A fast, friendly waveform viewer for VCD, FST and GHW files'
arch=('x86_64' 'aarch64')
url='https://weft.fnord.tech/'
license=('MIT OR Apache-2.0')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('vulkan-driver: GPU rendering through Vulkan, else Weft falls back to OpenGL')
makedepends=('cargo')
# With makepkg's lto option, the C log shim in wayland-backend compiles to GCC LTO bytecode only. rustc bundles
# it into the crate's rlib without indexing its symbols, so no linker pulls it in and the link fails.
options=('!lto')
conflicts=('weft-bin')
source=("$pkgname-$pkgver.tar.gz::https://github.com/lukad/weft/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bbf6054ef5550b8112295d127d7092ac98f1c37bde93db22abad3e3e94027d1a')

_cargo_env() {
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Keeps the build paths out of panic messages, mapped where makepkg's debug option maps them.
  local remap="--remap-path-prefix=$srcdir=${DBGSRCDIR:-/usr/src/debug}/$pkgbase"
  [[ " ${RUSTFLAGS:-} " == *" $remap "* ]] || export RUSTFLAGS="${RUSTFLAGS:-} $remap"
}

prepare() {
  cd "$pkgname-$pkgver"
  _cargo_env
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  _cargo_env
  cargo build --frozen --release -p weft
  cargo run --frozen --release -p xtask -- icons target/icon
}

check() {
  cd "$pkgname-$pkgver"
  _cargo_env
  cargo test --frozen --release -p weft-core
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/weft "$pkgdir/usr/bin/weft"
  install -Dm644 packaging/linux/tech.fnord.weft.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 packaging/linux/tech.fnord.weft.metainfo.xml -t "$pkgdir/usr/share/metainfo"
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "target/icon/weft-$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/tech.fnord.weft.png"
  done
  install -Dm644 assets/icon/weft.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/tech.fnord.weft.svg"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname"
}
