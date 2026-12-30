# Maintainer: Marco Ziliani (rylos)
pkgname=abb-agent
_pkgname=abb-agent
pkgver=0.2.28
pkgrel=1
pkgdesc="Replacement for the Synology Active Backup for Business Linux agent: any distro and kernel, first-class btrfs, bare-metal restore (https://github.com/rylos/abb-agent)"
arch=('x86_64' 'aarch64')
url="https://github.com/rylos/abb-agent"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=("$_pkgname-git" "$_pkgname-bin")
backup=('etc/abb-agent.toml')
# ring compiles C code: GCC LTO objects cannot be linked by the Rust toolchain.
options=('!lto')
install=abb-agent.install
source=("$_pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('dc7829ef6fd56b95fa4f4b1acd3c65943b8165d412b6062cb1b18b6c9b04a970')

prepare() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p abb-agent -p abb-restore
}

check() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release
}

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 target/release/abb-agent "$pkgdir/usr/bin/abb-agent"
  install -Dm755 target/release/abb-restore "$pkgdir/usr/bin/abb-restore"
  install -Dm644 packaging/systemd/abb-agent.service "$pkgdir/usr/lib/systemd/system/abb-agent.service"
  install -Dm644 packaging/systemd/abb-agent-fixup.service "$pkgdir/usr/lib/systemd/system/abb-agent-fixup.service"
  install -Dm644 packaging/systemd/abb-agent.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/abb-agent.conf"
  # A file that never changes, so that updates leave no .pacnew of it (do not edit it: any
  # change makes one for everybody). The settings are in the template next to it.
  install -Dm644 packaging/etc-abb-agent.toml "$pkgdir/etc/abb-agent.toml"
  install -Dm644 packaging/abb-agent.toml "$pkgdir/usr/share/$_pkgname/abb-agent.toml"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
