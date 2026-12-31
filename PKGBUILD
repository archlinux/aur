# Maintainer: TuroYT <https://github.com/TuroYT>
# Written by the release workflow of https://github.com/TuroYT/rustycrew, from packaging/aur.
# Please propose changes there: the next release replaces this file.

pkgname=rustycrew-bin
pkgver=0.4.1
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
sha256sums_x86_64=('27794e8eae9135c082ddbab3f83704608b2834a0555e32182f7f8d1819ca420d')
sha256sums_aarch64=('529ab46700c2b6f91d057b2658aae7fdce22630dc77827b5bcc1046fdc97d037')

package() {
  cd "rustycrew-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 rustycrew -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE NOTICE THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
