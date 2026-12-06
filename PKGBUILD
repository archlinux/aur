# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=cargo-steward
pkgname=cargo-steward-bin
pkgver=0.2.6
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
sha256sums_x86_64=('c529f436daeb1ee18900b25896a9a6f415bedeef86ca9fe8b0255cc15ce17b77')
sha256sums_aarch64=('a8f82ff3e0059096217a7f6b25115174fc070c48eebd0d34bd92e945074be981')
options=('!debug')

package() {
  cd "$srcdir"

  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
