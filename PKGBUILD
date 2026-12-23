# Maintainer: Jonatan Jonasson <notes@madeingotland.com>

pkgname=ghf-bin
pkgver=0.3.0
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
sha256sums_x86_64=('72813a853d8175a43ab7faf625a7af02f07e3c6d9a5fc25ec954f50eb6d45cb2')
sha256sums_aarch64=('00d902d04faf0f089290b7c6b317335bf63be26141b4f2878b9c01538412b7bd')

package() {
  cd "ghf-$pkgver-$CARCH-unknown-linux-gnu"

  install -Dm755 ghf "$pkgdir/usr/bin/ghf"
  install -Dm644 completions/ghf.bash "$pkgdir/usr/share/bash-completion/completions/ghf"
  install -Dm644 completions/ghf.fish "$pkgdir/usr/share/fish/vendor_completions.d/ghf.fish"
  install -Dm644 completions/_ghf "$pkgdir/usr/share/zsh/site-functions/_ghf"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-NOTICES.md
}
