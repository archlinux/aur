# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=meros-evidence-index
pkgver=0.4.5
pkgrel=1
pkgdesc='Index Markdown evidence, inspect backlinks and recover local Meros index snapshots'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/meros'
license=('MIT OR Apache-2.0')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
source=("$url/releases/download/v$pkgver/meros-$pkgver-source.tar.gz")
sha256sums=('38a075b9ba75fd927b9b6bb87497533284bea5ee57b20573ea86ac8ca75634be')

build() {
  cd "meros-$pkgver/tools/evidence-index"
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir/meros-$pkgver=/usr/src/meros-$pkgver"
  cargo build --release --locked --target-dir target
}

check() {
  cd "meros-$pkgver/tools/evidence-index"
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir/meros-$pkgver=/usr/src/meros-$pkgver"
  cargo test --release --locked --target-dir target
}

package() {
  cd "meros-$pkgver"
  install -Dm755 tools/evidence-index/target/release/evidence-index "$pkgdir/usr/bin/evidence-index"
  install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname"
}
