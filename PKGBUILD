# Maintainer: CPT-Dawn <ping@cptdawn.dev>
pkgname=voidlink-git
pkgver=1.1.0.r7.g2bb0494
pkgrel=1
pkgdesc="Keyboard-first Bluetooth manager for the terminal (TUI for BlueZ), latest main"
arch=('x86_64' 'aarch64')
url="https://github.com/CPT-Dawn/VoidLink"
license=('MIT')
depends=('bluez' 'dbus' 'glibc' 'libgcc')
makedepends=('cargo' 'git')
optdepends=('ttf-nerd-fonts-symbols-mono: device and status icons (or run with --no-nerd-font)'
            'pipewire-audio: connect Bluetooth headphones and speakers'
            'bluez-utils: bluetoothctl for troubleshooting')
provides=('voidlink')
conflicts=('voidlink' 'voidlink-bin')
install=voidlink.install
source=("voidlink::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/voidlink"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/voidlink"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/voidlink"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$srcdir/voidlink"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release
}

package() {
  cd "$srcdir/voidlink"
  install -Dm755 target/release/voidlink "$pkgdir/usr/bin/voidlink"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 default_config.toml "$pkgdir/usr/share/doc/$pkgname/config.toml"
}
