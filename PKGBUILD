# Maintainer: Mahfuz Shaikh <mah3uz@gmail.com>

pkgname=sysman
pkgver=0.4.0
pkgrel=1
pkgdesc='System monitor for Linux: a metrics collector daemon with crash log and history, and a GPUI app'
arch=('x86_64')
url='https://github.com/mah3uz/sysman'
license=('MIT')
depends=(
  'gcc-libs' 'glibc'
  'iproute2' 'fontconfig'
  'libbpf'
  'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'libxau' 'libxdmcp'
  'wayland' 'libglvnd' 'vulkan-icd-loader'
)
makedepends=('cargo' 'clang' 'libbpf' 'librsvg')
optdepends=(
  'nvidia-utils: NVIDIA GPU metrics through NVML'
  'smartmontools: SATA drive health'
)
install=sysman.install
# makepkg's LTO turns the bundled SQLite into GCC bitcode that Rust's linker cannot read
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e330ba540457b17115b0dc3b7a02db00c4d7ff8b537c67b30099de88431b8da9')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
  # the tests in check() leave a sysmanctl with made-up data in target/release
  install -Dm755 target/release/{sysman,sysmand,sysman-helper,sysmanctl} -t built/
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release --workspace
}

package() {
  cd "$pkgname-$pkgver"
  dist/stage.sh built "$pkgdir" "$pkgname"
}
