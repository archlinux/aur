# Maintainer: LIghtJUNction <lightjunction dot me at gmail dot com>
pkgname=lightjunction-bin
pkgver=0.5.5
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
sha256sums_x86_64=('18bb38809929cc28cb8153c6de815f300278fcbc5a9adefdb3dae143824d5ec3')
sha256sums_aarch64=('2d63f4560a0db0bd1648f6d855894881ffef7a68a6656c63e9e377c0cd927d91')

package() {
  install -Dm755 "$srcdir/lightjunction" "$pkgdir/usr/bin/lightjunction"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
