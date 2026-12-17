pkgname=dcr-bin
pkgver=0.9.8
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
source_x86_64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.8/dcr-x86_64-unknown-linux-musl-0.9.8")
sha256sums_x86_64=('21eb9a7a3a57618ebb55a902b7675cbb1678b728cc86d047794c47ad58e7b066')
source_aarch64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.8/dcr-aarch64-unknown-linux-musl-0.9.8")
sha256sums_aarch64=('fb78bbe09bbcdbb743a37cbbaab000cc7ed6d88f0ad3fd0a1d1e012ad2520484')
source_i686=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.8/dcr-i686-unknown-linux-musl-0.9.8")
sha256sums_i686=('310f33c2d93b52a0049dd2a15d2d4a581ec13f807212ad2adbb11e76563e3612')
source_armv7h=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.8/dcr-armv7-unknown-linux-musleabihf-0.9.8")
sha256sums_armv7h=('362caa88822f5620fc47903a01e228d27bad87a5b440aeeaca087a463eec6768')
source_riscv64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.8/dcr-riscv64gc-unknown-linux-musl-0.9.8")
sha256sums_riscv64=('7a8b923312fd52abc63b5ccec7d2469223bff39181fde131a805600921ead102')

package() {
  install -Dm755 "$srcdir/dcr-$pkgver" "$pkgdir/usr/bin/dcr"
}
