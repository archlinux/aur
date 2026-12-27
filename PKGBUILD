# Maintainer: deeadly at Discord

pkgname=tapes
pkgver=0.1.12beta.1
_tag=v0.1.12-beta.1
pkgrel=1
pkgdesc='Atomic dotfiles switcher for Linux and ricing'
arch=('x86_64' 'aarch64')
url="https://github.com/futurekismo-oss/tapes"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo')
conflicts=('tapes-bin' 'tapes-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('3ae22e150d8c83cc8ea1ea3b2b78089e44359084c730e2be456195b585e41db5')

prepare() {
  cd "$pkgname-${_tag#v}"
  # Upstream's config forces sccache and mold, which are not guaranteed to
  # exist in a clean build environment.
  rm -f .cargo/config.toml
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-${_tag#v}"
  cargo build --release --frozen
}

package() {
  cd "$pkgname-${_tag#v}"
  install -Dm755 target/release/tapes "$pkgdir/usr/bin/tapes"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
