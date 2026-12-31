# Maintainer: TuroYT <https://github.com/TuroYT>
# Written by the release workflow of https://github.com/TuroYT/rustycrew, from packaging/aur.
# Please propose changes there: the next release replaces this file.

pkgname=rustycrew-bin
pkgver=0.4.3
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
sha256sums_x86_64=('f705dad6f411d3f7a436166523b7873c6e6f419a118366dba5ae0db555d76448')
sha256sums_aarch64=('0811acdd7e8a70865d6ca5364b9cca4628b40fd708d791b11d036a85cdaaabaf')

package() {
  cd "rustycrew-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 rustycrew -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE NOTICE THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
