# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=cargo-steward
pkgname=cargo-steward-bin
pkgver=0.2.7
pkgrel=1
pkgdesc="Cargo build-output manager: debug-artifact removal and stale build-directory cleanup"
arch=('x86_64' 'aarch64')
url="https://github.com/0xdoublesharp/cargo-steward"
license=('MIT')
depends=('libgcc')
provides=("cargo-steward=$pkgver")
conflicts=('cargo-steward')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::https://github.com/0xdoublesharp/$_pkgname/releases/download/v$pkgver/$_pkgname-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::https://github.com/0xdoublesharp/$_pkgname/releases/download/v$pkgver/$_pkgname-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('114078148a2edce8e2b6483204f00f094a7fde74eb3353c0d3b5ac782f5a519f')
sha256sums_aarch64=('b4a38a848d67a06980155fba33e2dfe0f104ceb57b160400a62068ca58565ceb')
options=('!debug')

package() {
  cd "$srcdir"

  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
