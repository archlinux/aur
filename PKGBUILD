# Maintainer: Elmar Athmer <elmar+aur at athmer dot org>
pkgname=silverbullet-cli
pkgver=3.0.1
pkgrel=1
pkgdesc='Official command-line client for SilverBullet'
arch=('x86_64' 'aarch64')
url='https://github.com/silverbulletmd/silverbullet'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
optdepends=('xdg-utils: open URLs from the CLI')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('ed571f44d042fe860dba5ef1f1774d6b1ad481aebc55ca4b25e536901915586e')

prepare() {
  cd "silverbullet-$pkgver"
  printf '{"version":"%s"}\n' "$pkgver" > version.json
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "silverbullet-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  CFLAGS="$CFLAGS -fno-lto" cargo build --frozen --release --manifest-path bin/sb/Cargo.toml
}

check() {
  cd "silverbullet-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  CFLAGS="$CFLAGS -fno-lto" cargo test --frozen --manifest-path bin/sb/Cargo.toml
}

package() {
  cd "silverbullet-$pkgver"
  install -Dm755 target/release/sb "$pkgdir/usr/bin/sb"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}
