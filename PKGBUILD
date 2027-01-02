# Maintainer: darkstardevx <dev@cybercoretech.net>

pkgname=vortexwall
pkgver=0.6.1
pkgrel=1
pkgdesc="Bans addresses that keep failing to log in, with nftables: watches SSH and 31 other programs, with a terminal interface"
arch=('x86_64' 'aarch64')
url="https://cybercoretech.github.io/vortexwall/"
license=('MIT')
depends=('glibc' 'libgcc' 'nftables' 'systemd')
makedepends=('cargo')
optdepends=('curl: blocklists and messages about bans')
options=('!lto')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/cybercoretech/vortexwall/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ce92de7ce0d71cf285d14115b61fc0a7777b93582658c6a317e3dbc02f600483')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  scripts/stage target/release/vortexwall "$pkgdir"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
