# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=meros-evidence-index
pkgver=0.3.0
pkgrel=1
pkgdesc='Index Markdown evidence, inspect backlinks and recover local Meros index snapshots'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/meros'
license=('MIT OR Apache-2.0')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
source=("$url/releases/download/v$pkgver/meros-$pkgver-source.tar.gz")
sha256sums=('b337a76e3a281cb6f681ae0abcfc2ad6a490cdf5115e384cc1b27059f09f8aec')

build() {
  cd "meros-$pkgver/tools/evidence-index"
  cargo build --release --locked --target-dir target
}

check() {
  cd "meros-$pkgver/tools/evidence-index"
  cargo test --release --locked --target-dir target
}

package() {
  cd "meros-$pkgver"
  install -Dm755 tools/evidence-index/target/release/evidence-index "$pkgdir/usr/bin/evidence-index"
  install -Dm644 LICENSE-MIT -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname"
}
