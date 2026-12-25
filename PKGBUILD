# Maintainer: Alexander Beck <dev@daallexx.eu>

pkgname=monocle
pkgver=1.6.4
pkgrel=1
pkgdesc='See through all BGP data with a monocle'
arch=('x86_64')
url='https://github.com/bgpkit/monocle'
license=('MIT')
depends=('libgcc' 'openssl')
makedepends=('cargo' 'cmake' 'git')
source=("git+https://github.com/bgpkit/monocle#tag=v${pkgver}")
sha512sums=('3d9f3f5056e76cbbb32f4d02e0e7d18360383cc75d05dfbae741801ec1c11458428b700748a25d5ceb00d5692291ee6bae2cd1fbba55efe5e00e45fbe568964e')

options=(!debug !lto)

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --all-features
}

package() {
  cd "$pkgname"
  install -Dm 755 "target/release/$pkgname" -t "$pkgdir/usr/bin"
  install -Dm 644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm 644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

