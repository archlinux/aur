# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=bald-bin
pkgver=1.1.0
pkgrel=1
pkgdesc='Linker for ELF, Mach-O, PE/COFF, and WebAssembly (upstream binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/kevinheavey/bald'
license=('MIT')
depends=('glibc')
optdepends=('llvm-libs: linking LLVM bitcode' 'llvm: building an LTO helper for the local LLVM SDK' 'clang: compiling an LTO helper')
provides=("${pkgname%-bin}=$pkgver")
conflicts=("${pkgname%-bin}")
# Preserve upstream's symbol table for profiling the linker itself.
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/bald-x86_64-unknown-linux-gnu-v${pkgver}.tgz")
source_aarch64=("${url}/releases/download/v${pkgver}/bald-aarch64-unknown-linux-gnu-v${pkgver}.tgz")
sha256sums_x86_64=('4b2934f4f9345bf8509afef316e84899ee510df3d4939bd8e357d6cb39f083f7')
sha256sums_aarch64=('e50d37a2df034b153bf79c2d45b2a93d5f26963a67af41dc939eb7d95965f41b')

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
