# Maintainer: alpwrk <x@alpwrk.cc>

pkgname=alaska
pkgver=0.1.0
pkgrel=1
pkgdesc='A simple, fast terminal music player for local files and OpenSubsonic servers'
arch=(x86_64)
# ring's pre-assembled asm objects fail to link when makepkg injects -flto
options=(!lto)
url='https://github.com/alpwrk/alaska'
license=(MIT)
depends=(alsa-lib opus)
makedepends=(rust pkgconf)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a23396b4091ff4616cd317d9b19e146b7389d8fd69387123d4aac4e0a839c69d')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked
}

build() {
  cd "$pkgname-$pkgver"
  cargo build --release --frozen
}

check() {
  cd "$pkgname-$pkgver"
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/alaska "$pkgdir/usr/bin/alaska"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
