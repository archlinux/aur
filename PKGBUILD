# Maintainer: Norbert Preining <norbert@preining.info>
pkgname=immurok
pkgver=0.9.4
pkgrel=1
pkgdesc='Wireless fingerprint key companion: BLE daemon, PAM module, CLI/TUI, GTK settings app'
arch=('x86_64' 'aarch64')
url='https://github.com/immurok/app-linux-rs'
license=('Apache-2.0')
depends=(
  bluez        # BLE stack the daemon talks to over D-Bus
  cairo
  dbus
  glib2
  glibc
  gtk4
  libadwaita
  libgcc
  libnotify    # notify-send, used by the session agent
  pam
  pango
  polkit       # pkexec for immurok-pam-helper
  python
  python-dbus-fast
  python-gobject
)
makedepends=(cargo)
# ring's C code built with -flto=auto doesn't link into the Rust binaries
options=('!lto')
backup=('etc/xdg/autostart/com.immurok.Settings.desktop')
install=immurok.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('58864e8b3c0f57e68472bf0801d281fb478fb5f503ddf8a88b24071e80394228')

prepare() {
  cd app-linux-rs-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd app-linux-rs-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
  # pam/Makefile hardcodes CFLAGS; pass ours (and LDFLAGS, it compiles+links in one step)
  make -C pam CFLAGS="$CFLAGS $LDFLAGS -fPIC -Wall -Wextra"
}

check() {
  cd app-linux-rs-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release --workspace
  make -C pam test
}

package() {
  cd app-linux-rs-$pkgver
  # upstream's own staging script: same layout as their nfpm archlinux package
  TARGET_DIR="$PWD/target/release" bash packaging/stage.sh "$srcdir/stage"
  cp -a "$srcdir/stage/root/." "$pkgdir/"
  install -Dm755 pam/pam_immurok.so -t "$pkgdir/usr/lib/security/"
}
