# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=bald
pkgver=1.1.0
pkgrel=1
pkgdesc='Linker for ELF, Mach-O, PE/COFF, and WebAssembly'
arch=('x86_64' 'aarch64')
url='https://github.com/kevinheavey/bald'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'llvm-libs')
makedepends=('rust' 'clang' 'llvm')
# GCC LTO objects from the bundled allocator cannot be linked by Rust's LLVM linker.
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7b43ca88ac9192300c8fd2a52521715b54fe8c3b756604c71d341038dfdc76bd')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  LLVM_CONFIG=/usr/bin/llvm-config cargo build --frozen --release -p bald --bin bald
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/bald "$pkgdir/usr/bin/bald"
  local _license_dir="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE "$_license_dir/LICENSE"
  install -Dm644 third-party/rayon/LICENSE-MIT "$_license_dir/rayon/LICENSE-MIT"
  install -Dm644 third-party/rayon-core/LICENSE-MIT "$_license_dir/rayon-core/LICENSE-MIT"
}

latestver() {
  gh api "repos/${url#https://github.com/}/releases/latest" --jq '.tag_name | ltrimstr("v")'
}
