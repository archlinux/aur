# Maintainer: cinderflaer <https://github.com/cinderflaer>

pkgname=rootgate
pkgver=0.1.0
pkgrel=1
pkgdesc="Stylizable Windows-UAC-style Polkit and sudo elevation agent for Linux/Wayland"
arch=('x86_64' 'aarch64')
url="https://github.com/cinderflaer/rootgate"
license=('MIT')
depends=(
  'bash'
  'glib2'
  'glibc'
  'gtk4'
  'gtk4-layer-shell'
  'libgcc'
  'pam'
  'polkit'
)
makedepends=('cargo')
optdepends=(
  'sudo: passwordless Allow/Deny Wayland overlay for sudo commands'
)
options=('!lto')
install=rootgate.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('86f09cc4e7c25c5a97a595dceea461fce7d1818e2eed0826e047d81f1d99a61d')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  local host_triple
  host_triple="$(rustc -vV | sed -n 's/^host: //p')"
  cargo fetch --locked --target "$host_triple"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 "target/release/rootgate-agent" "$pkgdir/usr/bin/rootgate-agent"
  install -Dm755 "target/release/libpam_rootgate.so" "$pkgdir/usr/lib/security/pam_rootgate.so"
  install -Dm755 "dist/rootgate-setup" "$pkgdir/usr/bin/rootgate-setup"

  install -Dm644 "themes/default.css" "$pkgdir/usr/share/rootgate/themes/default.css"
  install -Dm644 "dist/10-rootgate.sudoers" "$pkgdir/usr/share/rootgate/10-rootgate.sudoers"
  install -Dm644 "dist/rootgate-agent.service" "$pkgdir/usr/lib/systemd/user/rootgate-agent.service"
  install -Dm644 "dist/90-rootgate.preset" "$pkgdir/usr/lib/systemd/user-preset/90-rootgate.preset"

  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
