pkgname=dcr-bin
pkgver=0.9.9
pkgrel=1
pkgdesc="Cargo-like utility to manage C/C++ projects (pre-compiled musl binary)"
arch=('x86_64' 'aarch64' 'i686' 'armv7h' 'riscv64')
url="https://github.com/dexoron-dev/dcr"
license=('GPL-3.0-or-later')
provides=('dcr')
conflicts=('dcr')
optdepends=(
  'gcc: build C/C++ projects with GCC'
  'clang: build C/C++ projects with Clang'
)
source_x86_64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.9/dcr-x86_64-unknown-linux-musl-0.9.9")
sha256sums_x86_64=('6180ee75cfdca25dde04224d87d097ead9db73b012ae43dc74dee6a81558628c')
source_aarch64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.9/dcr-aarch64-unknown-linux-musl-0.9.9")
sha256sums_aarch64=('90c21062a751ad11f10677713899f2e5463a93c72bf1bc1a670dc17ef8929e32')
source_i686=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.9/dcr-i686-unknown-linux-musl-0.9.9")
sha256sums_i686=('09141a6a68d19b8f8ac128871e48489dff243f2fcffa680dbefce1f857f3aed8')
source_armv7h=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.9/dcr-armv7-unknown-linux-musleabihf-0.9.9")
sha256sums_armv7h=('1befcb4a69813aa4288da6c25437fcbae85c8cbbbd6b32896c3de9cd74729d0e')
source_riscv64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.9/dcr-riscv64gc-unknown-linux-musl-0.9.9")
sha256sums_riscv64=('3dab55b1ffb6b0575fb7e095d688835090d56b734dbbd6ce5a986df90c0768e0')

package() {
  install -Dm755 "$srcdir/dcr-$pkgver" "$pkgdir/usr/bin/dcr"
}
