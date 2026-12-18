# Maintainer: Takahashi Rinta <mc1586182829@outlook.com>
pkgname=saiku
pkgver=1.2.0
pkgrel=1
pkgdesc='Saiku: DSH-powered dispatch CLI and skill for worker agents'
# CI 实际构建并验证的是 x86_64；aarch64 不写成已支持，改由源码自行构建。
arch=('x86_64')
url='https://github.com/ProjectArcturius/saiku'
license=('Apache-2.0')
depends=('gcc-libs' 'glibc' 'nodejs>=24' 'npm' 'git')
makedepends=('cargo')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver-source.tar.gz")
sha256sums=('f45201eb34fbd252ca36e609d9e876023eb79a7725d36f1742470c5431dbc2dd')
options=('!lto')

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  export CARGO_TARGET_DIR="$srcdir/target"
  cargo fetch --locked
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export CARGO_TARGET_DIR="$srcdir/target"
  cargo build --release --locked --offline --no-default-features -p saiku-cli
}

check() {
  cd "$srcdir/$pkgname-$pkgver"
  export CARGO_TARGET_DIR="$srcdir/target"
  cargo test --locked --offline -p saiku-core -p saiku-dsh -p saiku-cli --features saiku-cli/test-runtime
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 "$srcdir/target/release/saiku" "$pkgdir/usr/bin/saiku"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/doc/$pkgname/NOTICE"
  install -Dm644 docs/INSTALL.md "$pkgdir/usr/share/doc/$pkgname/INSTALL.md"
}
