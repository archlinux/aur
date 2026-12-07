# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=tidy
pkgname=tidyrs-bin
pkgver=2.2.1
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
sha256sums_x86_64=('88dc0c236a5b414b51b667d5953b8299aa2ac7fbb6e8f5eb5b15b259a1129ad9')
sha256sums_aarch64=('e0f0750bcc452b31392ef15538fe1b77c3d873f2afdfe900a2681c62e6332c00')
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-aarch64-unknown-linux-musl.tar.gz")

package() {
  install -Dm755 "$_pkgname" "$pkgdir/usr/bin/tidyrs"
  install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
