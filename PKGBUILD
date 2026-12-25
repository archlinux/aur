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
sha256sums_x86_64=('1e0819917efb1e3bc76e49cee9cb6a7859fe17b3eb1726979a36788d8fa1eba2')
source_aarch64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-aarch64-unknown-linux-musl-0.10.1")
sha256sums_aarch64=('35113a1100f750f0d7294fe13c6b3d484552116c62bbfc065e896fd5ec5da26c')
source_i686=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-i686-unknown-linux-musl-0.10.1")
sha256sums_i686=('a1e2e71f8019b0d07a02e032507dc7d9eb86baaec84e249afd73cc6db422e23b')
source_armv7h=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-armv7-unknown-linux-musleabihf-0.10.1")
sha256sums_armv7h=('a6f846ceef64c53a63efec8b644ec803d14bff21297603b9177a2bcca2fbb6dc')
source_riscv64=("dcr-$pkgver::https://github.com/dexoron-dev/dcr/releases/download/v0.10.1/dcr-riscv64gc-unknown-linux-musl-0.10.1")
sha256sums_riscv64=('6025d75a379df128cb3047c7b8c2e0a6f4dafde15e40e94b7be3919db523f3eb')

package() {
  install -Dm755 "$srcdir/dcr-$pkgver" "$pkgdir/usr/bin/dcr"
}
