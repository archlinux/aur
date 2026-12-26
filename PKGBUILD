# Maintainer: Jonatan Jonasson <notes@madeingotland.com>

pkgname=ghf-bin
pkgver=0.3.1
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
sha256sums_x86_64=('bc84babfae3eb6b324c0e6171cc0ccb767a7b30406b514213843342a616a87ab')
sha256sums_aarch64=('7a4fe0188d325f7b08f3e21bf0af0b0bf9e21eb8f8fa3ecf4cc11980b1b20ed1')

package() {
  cd "ghf-$pkgver-$CARCH-unknown-linux-gnu"

  install -Dm755 ghf "$pkgdir/usr/bin/ghf"
  install -Dm644 completions/ghf.bash "$pkgdir/usr/share/bash-completion/completions/ghf"
  install -Dm644 completions/ghf.fish "$pkgdir/usr/share/fish/vendor_completions.d/ghf.fish"
  install -Dm644 completions/_ghf "$pkgdir/usr/share/zsh/site-functions/_ghf"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-NOTICES.md
}
