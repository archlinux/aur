pkgname=dcr-bin
pkgver=0.10.1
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
source_x86_64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-x86_64-unknown-linux-musl-0.10.1")
sha256sums_x86_64=('c1325deef7099ef3f4e67406b44d45d14cea352f3d5b7dde45ee8e4c93fa10e9')
source_aarch64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-aarch64-unknown-linux-musl-0.10.1")
sha256sums_aarch64=('e4bdb3e2177950befff5125c24ac68a6620fffde8669cfa34da7720e3b4a212e')
source_i686=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-i686-unknown-linux-musl-0.10.1")
sha256sums_i686=('54a0441500ad3271adc4bf27a5e3c76f68ec588c0d2f61550d2ec50acc2b9cb1')
source_armv7h=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-armv7-unknown-linux-musleabihf-0.10.1")
sha256sums_armv7h=('19edd85dc5c967c9596174985cca7b913805a3b8c806f2c3ce9ba529734bd9f5')
source_riscv64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-riscv64gc-unknown-linux-musl-0.10.1")
sha256sums_riscv64=('a57fdb40612ed9a759257930ca9248136883ae790fdd049875df3f7a1eb0753b')

package() {
  install -Dm755 "$srcdir/dcr-$pkgver" "$pkgdir/usr/bin/dcr"
}
