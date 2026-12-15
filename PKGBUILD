# Maintainer: Václav Kubernát <sir.venceslas at gmail.com>

pkgname=systemd-lsp-git
pkgver=2026.12.03.r1.g621d50c
pkgrel=1
pkgdesc='Language Server Protocol implementation for systemd unit files'
arch=('x86_64')
url='https://github.com/JFryy/systemd-lsp'
license=('MIT')
makedepends=('git' 'cargo')
source=("git+$url")
b2sums=('SKIP')
options=(!debug !lto)

pkgver() {
  cd "$srcdir/systemd-lsp"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/systemd-lsp"
  cargo build --release
}

package() {
  install -Dm755 "$srcdir/systemd-lsp/target/release/systemd-lsp" "$pkgdir/usr/bin/systemd-lsp"
}
