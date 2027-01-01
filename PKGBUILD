# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=nufmt
pkgname=nufmt-bin
pkgver=0.1.7
pkgrel=1
pkgdesc="AST-based formatter for Nushell scripts, built on Nushell's own parser"
arch=('x86_64' 'aarch64')
url="https://github.com/nushell/nufmt"
license=('MIT')
depends=('libgcc')
provides=("nufmt=$pkgver")
conflicts=('nufmt' 'nufmt-git')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.xz::https://github.com/nushell/$_pkgname/releases/download/v$pkgver/$_pkgname-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.xz::https://github.com/nushell/$_pkgname/releases/download/v$pkgver/$_pkgname-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('b5fa22416f43904d471b6378dbbfe1db4639b54388e356a3f3765e19e3528d96')
sha256sums_aarch64=('ffbcc90937eba6e55ec0e2890d91c79ee5859ec8a3ffc62b544f6d6ec8df07e9')
options=('!debug')

package() {
  cd "$srcdir"

  install -Dm755 "$_pkgname"-*-unknown-linux-*/"$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$_pkgname"-*-unknown-linux-*/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
