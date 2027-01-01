# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=ghf-bin
pkgver=0.4.1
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

package() {
  cd "ghf-$pkgver-$CARCH-unknown-linux-gnu"

  install -Dm755 ghf "$pkgdir/usr/bin/ghf"
  install -Dm644 completions/ghf.bash "$pkgdir/usr/share/bash-completion/completions/ghf"
  install -Dm644 completions/ghf.fish "$pkgdir/usr/share/fish/vendor_completions.d/ghf.fish"
  install -Dm644 completions/_ghf "$pkgdir/usr/share/zsh/site-functions/_ghf"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-NOTICES.md
}
sha256sums_x86_64=('ad5296285e920b7e9541b53a40f6a42591c53f128b760eaa8ddfec057ca8b28a')
sha256sums_aarch64=('7258d962b97f55c4a0ec29a09ca9a610485d4e022098abf39045afcdf4d3f790')
