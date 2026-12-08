# Maintainer: alpwrk <x@alpwrk.cc>

pkgname=alaska
pkgver=0.1.1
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
sha256sums=('525a19c25071a14b6e8737bcb2669f4fd97b58ffccb20145c609daa81a888781')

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
