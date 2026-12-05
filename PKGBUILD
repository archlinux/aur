# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=bald
pkgver=1.0.1
pkgrel=1
# Arch's glibc startup objects contain SFrame v3, which this release cannot link.
pkgdesc='ELF, Mach-O, PE/COFF, and WebAssembly linker (Arch glibc links fail)'
arch=('x86_64' 'aarch64')
url='https://github.com/kevinheavey/bald'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'llvm-libs')
makedepends=('rust' 'clang' 'llvm')
# GCC LTO objects from the bundled allocator cannot be linked by Rust's LLVM linker.
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('54522657483a15ef100ad287c67136ca72e3f3b4019e3395ca8477d8f98a0ba4')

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
