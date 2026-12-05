# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=bald-bin
pkgver=1.0.1
pkgrel=1
# Arch's glibc startup objects contain SFrame v3, which this release cannot link.
pkgdesc='Prebuilt ELF, Mach-O, PE/COFF, and WebAssembly linker (Arch glibc links fail)'
arch=('x86_64' 'aarch64')
url='https://github.com/kevinheavey/bald'
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('llvm-libs: linking LLVM bitcode' 'llvm: building an LTO helper for the local LLVM SDK' 'clang: compiling an LTO helper')
provides=("${pkgname%-bin}=$pkgver")
conflicts=("${pkgname%-bin}")
# Preserve upstream's symbol table for profiling the linker itself.
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/bald-linker-bald-linux-x64-gnu-${pkgver}.tgz")
source_aarch64=("${url}/releases/download/v${pkgver}/bald-linker-bald-linux-arm64-gnu-${pkgver}.tgz")
sha256sums_x86_64=('a738890ea0167fcf26f0ea044f14b94157a604125526ba1acfe9169d1d2998c6')
sha256sums_aarch64=('499ea09c51653c091db1a296ad894c13c195d2e25a64ce15c4fb8b2d592bae0d')

package() {
  cd package
  install -Dm755 bin/bald "$pkgdir/usr/bin/bald"
  local _license_dir="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE "$_license_dir/LICENSE"
  cp -r --no-preserve=mode,ownership licenses "$_license_dir/third-party"
  find "$_license_dir/third-party" -type f -exec chmod 644 {} +
}

latestver() {
  gh api "repos/${url#https://github.com/}/releases/latest" --jq '.tag_name | ltrimstr("v")'
}
