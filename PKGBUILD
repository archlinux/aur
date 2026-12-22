pkgname=dcr-bin
pkgver=0.10.0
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
source_x86_64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.0/dcr-x86_64-unknown-linux-musl-0.10.0")
sha256sums_x86_64=('968b6361243530b3556f2869ff3470c40cd8c2e41e56c244242fa9498f95b650')
source_aarch64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.0/dcr-aarch64-unknown-linux-musl-0.10.0")
sha256sums_aarch64=('25f5596d979e2d32206c49bc96e964fca70019ef732593f7ef46321d52768643')
source_i686=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.0/dcr-i686-unknown-linux-musl-0.10.0")
sha256sums_i686=('033cd5df40264008cf1926c12db14189e4dfa435c04246aafeaaf983e4622598')
source_armv7h=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.0/dcr-armv7-unknown-linux-musleabihf-0.10.0")
sha256sums_armv7h=('c580965bde049043b4c1d22b1a6011bd36afd1ec6d0ef464daad2ae0790827f9')
source_riscv64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.0/dcr-riscv64gc-unknown-linux-musl-0.10.0")
sha256sums_riscv64=('a9367a50ebffbad77ce1cceab26805bd71f7e6cd02736936f34b6a451396176b')

package() {
  install -Dm755 "$srcdir/dcr-$pkgver" "$pkgdir/usr/bin/dcr"
}
