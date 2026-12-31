# Maintainer: TuroYT <https://github.com/TuroYT>
# Written by the release workflow of https://github.com/TuroYT/rustycrew, from packaging/aur.
# Please propose changes there: the next release replaces this file.

pkgname=rustycrew-bin
pkgver=0.4.2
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
sha256sums_x86_64=('d323352cc0ffbd1c9521579b3994ac20fbbfc2a22d94deb6a89a6bbc98d26c2f')
sha256sums_aarch64=('5a0d8067dc6ccab8f17b88e1faabcb04b36ee234f523f07ca4dac6d4f0ba0f2e')

package() {
  cd "rustycrew-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 rustycrew -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE NOTICE THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
