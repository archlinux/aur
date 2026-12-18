# Maintainer: Ali <Im_wrench@proton.me>

pkgname=allp-manager
pkgver=0.6.12
pkgrel=1
pkgdesc="A transparent package-manager orchestrator for Linux (stable source release)"
arch=('x86_64' 'aarch64')
url="https://github.com/allp-manager/allp-manager"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo')
provides=('allp')
conflicts=('allp-manager-bin' 'allp-manager-git')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0075c47add6de6fc7d3fb235b640d96d15ae9a7ca1ac2ff6dce1de7aa968b666')

prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  export CARGO_HOME="$srcdir/cargo-home"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export CARGO_HOME="$srcdir/cargo-home"
  ALLP_GIT_SHA=a3dac61cd2e1545f030f20895979e8d9ab643010 ALLP_BUILD_CHANNEL=stable ALLP_BUILD_REVISION=0 ALLP_BUILD_OFFICIAL=0 cargo build --frozen --release
}

check() {
  cd "$srcdir/$pkgname-$pkgver"
  export CARGO_HOME="$srcdir/cargo-home"
  test "$(target/release/allp --version)" = "allp $pkgver" || return 1
  ALLP_BUILD_CHANNEL=development ALLP_BUILD_REVISION=1 ALLP_BUILD_OFFICIAL=0 cargo test --frozen --lib
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 target/release/allp "$pkgdir/usr/bin/allp"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
