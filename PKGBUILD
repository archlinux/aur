# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=cargo-steward
pkgname=cargo-steward-bin
pkgver=0.2.8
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
sha256sums_x86_64=('6141d80a2bb973a6798c4154618cdcc4be8935889624bae223965d6ace6e65c9')
sha256sums_aarch64=('6427714e1c0fc407fd6450d26b698806c168785c2d72ccc8abde4b3f086c7689')
options=('!debug')

package() {
  cd "$srcdir"

  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
