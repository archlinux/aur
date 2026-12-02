# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=nufmt
pkgname=nufmt-bin
pkgver=0.1.6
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
sha256sums_x86_64=('c572171305370f766917aa03795032d52202cd11ebc82e0a3324bbe23892f64e')
sha256sums_aarch64=('58d5ea818351001a2423d465c7fedb2624bd6ed15b655f86c832f0cd7c3bcd81')
options=('!debug')

package() {
  cd "$srcdir"

  install -Dm755 "$_pkgname"-*-unknown-linux-*/"$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$_pkgname"-*-unknown-linux-*/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
