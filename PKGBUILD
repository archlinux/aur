# Maintainer: Mikołaj <mikolaj.q@wp.pl>

pkgname=nudl
pkgver=1.4.0
pkgrel=2
pkgdesc="Unofficial downloader for Hyundai, Kia and Genesis (HMG) infotainment navigation firmware"
arch=('x86_64')
url="https://github.com/chenxiaolong/nudl"
license=('GPL-3.0-only')
depends=('gcc-libs')
makedepends=('cargo' 'git')
options=('!lto')

source=("$pkgname-$pkgver.tar.gz::https://github.com/chenxiaolong/nudl/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d30239b0d20d6efed86c19db7228a85197b6f0098f6721731b9e7a58837ae8dd')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  # aws-lc-sys links to libcrypto-awslc when it happens to be installed, and the
  # package would then depend on it without saying so; always use the bundled copy
  export AWS_LC_SYS_USE_SYSTEM=0
  cargo build --frozen --release --package nudl
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/$pkgname"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
