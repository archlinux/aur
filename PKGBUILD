pkgname=dcr-bin
pkgver=0.9.7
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
source_x86_64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.7/dcr-x86_64-unknown-linux-musl-0.9.7")
sha256sums_x86_64=('fa99ec8a2db8e32bd1dfbaf112e228637fb1ce5425f4eef0ce7c06ee6dd76889')
source_aarch64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.7/dcr-aarch64-unknown-linux-musl-0.9.7")
sha256sums_aarch64=('616afb237e38343121268e00eb12ff4fa02b3a539cdff415c1685bfe5965c7fc')
source_i686=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.7/dcr-i686-unknown-linux-musl-0.9.7")
sha256sums_i686=('cf27e813febf8ea16fed219e3790f964206d63837d7f8a41a627234987380a29')
source_armv7h=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.7/dcr-armv7-unknown-linux-musleabihf-0.9.7")
sha256sums_armv7h=('e9f668a288e103a8a432b0d17edb2cc0791469b3afc0bf7183a2333397944813')
source_riscv64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.9.7/dcr-riscv64gc-unknown-linux-musl-0.9.7")
sha256sums_riscv64=('c6a19b7e7cd06389a04c6078cbae5efc408266b9c59c7c24de3d4f39ef7b15b0')

package() {
  install -Dm755 "$srcdir/dcr-$pkgver" "$pkgdir/usr/bin/dcr"
}
