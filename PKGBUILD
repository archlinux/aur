# Maintainer: deeadly at Discord

pkgname=tapes
pkgver=0.1.10beta.2
_tag=v0.1.10-beta.2
pkgrel=1
pkgdesc='Atomic dotfiles switcher for Linux and ricing'
arch=('x86_64' 'aarch64')
url="https://github.com/futurekismo-oss/tapes"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo')
conflicts=('tapes-bin' 'tapes-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('58dc4f3af058d6b91d47f69e9e459856f06261d527d3da68071bb5c8cb456341')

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
