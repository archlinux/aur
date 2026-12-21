# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=tidy
pkgname=tidyrs-bin
pkgver=2.2.2
pkgrel=1
pkgdesc="Fast, Prettier-style code formatter written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/lukeed/$_pkgname"
license=('MIT')
depends=()
provides=("tidyrs=$pkgver")
conflicts=('tidyrs')
options=('!debug')
source=("LICENSE-$pkgver::https://raw.githubusercontent.com/lukeed/$_pkgname/v$pkgver/license")
sha256sums=('ba573393f24555ac0528612ad39665fab5bdcc80330a61096024bbf5f736526d')
sha256sums_x86_64=('bc64bac5b1c9cbad58a8e4697689678125f90f07345af95355a3d06ec98c377f')
sha256sums_aarch64=('5bcb644dce9b84c8384aa542be1dc2cf5cda9f7974db5a2443b93d168ca415a1')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-aarch64-unknown-linux-musl.tar.gz")

package() {
  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/tidyrs"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
