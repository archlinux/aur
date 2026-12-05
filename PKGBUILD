# Maintainer: LIghtJUNction <lightjunction dot me at gmail dot com>
pkgname=lightjunction-bin
pkgver=0.5.2
pkgrel=1
pkgdesc='Export public keys and encrypt files with age or OpenPGP'
arch=('x86_64' 'aarch64')
url='https://github.com/LIghtJUNction/lightjunction'
license=('LicenseRef-AUL-1.0-draft.1')
optdepends=('age: age encryption' 'gnupg: OpenPGP encryption')
provides=("lightjunction=$pkgver")
conflicts=('lightjunction')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/cli-v$pkgver/lightjunction-v$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/cli-v$pkgver/lightjunction-v$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('9d73e92aece8ebeef8bc93738fa52c537c2574663e42fe7c9a9de969c701274f')
sha256sums_aarch64=('abfc2cce049af450ff597e1b09e10d991590ffd00d0103bc1ff9717c1efd5832')

package() {
  install -Dm755 "$srcdir/lightjunction" "$pkgdir/usr/bin/lightjunction"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
