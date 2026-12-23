# Maintainer: Jonatan Jonasson <notes@madeingotland.com>

pkgname=ghf-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Counts a repository's code, tests, comments and docs, and finds its useless tests"
arch=('x86_64' 'aarch64')
url='https://github.com/OneNoted/ghf'
license=('MIT')
depends=(
  'curl'
  'git'
  'glibc'
)
optdepends=('github-cli: read private repositories with your GitHub login')
provides=('ghf')
conflicts=('ghf')
options=('!debug')
source_x86_64=("$url/releases/download/v$pkgver/ghf-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/ghf-$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('012d57ea636e76ed9d8e61114ac9e37c59edb5c424efff4aa52074d2a3771389')
sha256sums_aarch64=('0ab77f60c0a93465845b2b7106f27f9207a2bc0c487f426963ffa8dfc012028a')

package() {
  cd "ghf-$pkgver-$CARCH-unknown-linux-gnu"

  install -Dm755 ghf "$pkgdir/usr/bin/ghf"
  install -Dm644 completions/ghf.bash "$pkgdir/usr/share/bash-completion/completions/ghf"
  install -Dm644 completions/ghf.fish "$pkgdir/usr/share/fish/vendor_completions.d/ghf.fish"
  install -Dm644 completions/_ghf "$pkgdir/usr/share/zsh/site-functions/_ghf"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-NOTICES.md
}
