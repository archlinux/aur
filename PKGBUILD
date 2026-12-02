# Maintainer: deeadly at Discord

pkgname=tapes-git
_pkgname=tapes
pkgver=0.1.10beta.2.r5.ga3dae5b
pkgrel=1
pkgdesc='Atomic dotfiles switcher for Linux and ricing (git version)'
arch=('x86_64' 'aarch64')
url="https://github.com/futurekismo-oss/tapes"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo' 'git')
provides=('tapes')
conflicts=('tapes' 'tapes-bin')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --always --abbrev=7 \
    | sed -E 's/^v//; s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/; s/-beta/beta/'
}

prepare() {
  cd "$_pkgname"
  rm -f .cargo/config.toml
  cargo fetch --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$_pkgname"
  cargo build --release --offline
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/tapes "$pkgdir/usr/bin/tapes"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
