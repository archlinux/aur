# Maintainer: TuroYT <https://github.com/TuroYT>
# Written by the release workflow of https://github.com/TuroYT/rustycrew, from packaging/aur.
# Please propose changes there: the next release replaces this file.

pkgname=rustycrew-bin
pkgver=0.4.4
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
sha256sums_x86_64=('64b0d566f86199fe7d2dc76661023bfe8dc08920d109d89e25266aee05f52c84')
sha256sums_aarch64=('206d87cbd4019e89d10213df09d9839e86413c58a069305ccaf51b1f16fc24ea')

package() {
  cd "rustycrew-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 rustycrew -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE NOTICE THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
