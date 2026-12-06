# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=cargo-gc
pkgname=cargo-gc-bin
pkgver=0.2
pkgrel=1
pkgdesc="Generational garbage collection for Cargo build directories"
arch=('x86_64' 'aarch64')
url="https://github.com/leostera/cargo-gc"
license=('MIT')
depends=('libgcc')
provides=("cargo-gc=$pkgver")
conflicts=('cargo-gc')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::https://github.com/leostera/$_pkgname/releases/download/v$pkgver/$_pkgname-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::https://github.com/leostera/$_pkgname/releases/download/v$pkgver/$_pkgname-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d9c54f01095e39195173db70d97e792545a8d4745d30e80aabde33f2aa486601')
sha256sums_aarch64=('4b7e766d5e603efb5bfa274ba4c5f67b3b9b531c48930899b173930fe349178c')
options=('!debug')

package() {
  cd "$srcdir"

  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
