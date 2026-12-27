# Maintainer: TuroYT <https://github.com/TuroYT>
# Written by the release workflow of https://github.com/TuroYT/rustycrew, from packaging/aur.
# Please propose changes there: the next release replaces this file.

pkgname=rustycrew-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Run Claude Code, Codex and other coding agents from the browser: server and command line'
arch=('x86_64' 'aarch64')
url='https://github.com/TuroYT/rustycrew'
license=('MIT')
depends=('git' 'glibc' 'libgcc')
optdepends=('github-cli: pull requests')
provides=("rustycrew=$pkgver")
conflicts=('rustycrew')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/rustycrew-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/rustycrew-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('410d3022fcb574e740cbfd6b772685eeba10609e325f7d89c210ebf0ed1f9dcb')
sha256sums_aarch64=('87daca62ff22385ef4250ddf995d5769f40911c8d9907b3c674bdcae4d4805c6')

package() {
  cd "rustycrew-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 rustycrew -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE NOTICE THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
