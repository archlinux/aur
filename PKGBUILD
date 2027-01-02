# Maintainer: Matthias Schabhüttl <matthias@matthiasschabhuettl.com>
pkgname=bentwire
pkgver=0.20.1
pkgrel=1
pkgdesc='Desktop characters (Microsoft Agent and Office Assistant formats) for Wayland'
arch=(x86_64)
url='https://github.com/mschabhuettl/bentwire'
license=('MIT OR Apache-2.0' 'LGPL-2.1-or-later' 'OFL-1.1')
depends=(alsa-lib curl glibc libgcc libxkbcommon)
optdepends=('espeak-ng: speech output')
makedepends=(cargo pkgconf)
checkdepends=(dbus)
# libdeflate-sys builds C code: GCC LTO objects cannot be linked by rustc's lld
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('c489b4b04d7a6037b44f9d2196e8339cea7499d5a129bb87a151e48adf0deadb')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p bentwired -p bentwire -p bentwire-convert \
    -p bentwire-notify -p bentwire-mqtt --bin bentwired --bin bentwire \
    --bin bentwire-convert --bin bentwire-notify --bin bentwire-mqtt
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --workspace
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/{bentwired,bentwire,bentwire-convert,bentwire-notify,bentwire-mqtt} \
    -t "$pkgdir/usr/bin/"
  install -d "$pkgdir/usr/share/bentwire/characters"
  cp -r --no-preserve=ownership characters/builtin "$pkgdir/usr/share/bentwire/characters/"
  install -Dm644 packaging/dbus/org.bentwire.Agent.service -t "$pkgdir/usr/share/dbus-1/services/"
  install -Dm644 packaging/systemd/{bentwired,bentwire-notify,bentwire-mqtt}.service \
    -t "$pkgdir/usr/lib/systemd/user/"
  install -d "$pkgdir/usr/share/bentwire/clients"
  cp -a --no-preserve=ownership clients/{shell,claude-code,git,systemd} \
    "$pkgdir/usr/share/bentwire/clients/"
  rm "$pkgdir"/usr/share/bentwire/clients/*/test.sh
  install -Dm755 scripts/hardware-test.sh -t "$pkgdir/usr/share/bentwire/"
  sed 's|%h/.local/share/bentwire/systemd/|/usr/share/bentwire/clients/systemd/|' \
    clients/systemd/bentwire-failure@.service >bentwire-failure@.service
  install -Dm644 bentwire-failure@.service -t "$pkgdir/usr/lib/systemd/user/"
  install -Dm644 docs/man/*.1 -t "$pkgdir/usr/share/man/man1/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE-MIT LICENSE-APACHE assets/fonts/LICENSE-LGPL-2.1.txt assets/fonts/LICENSE-OFL-1.1.txt \
    -t "$pkgdir/usr/share/licenses/$pkgname/"
  # The fonts' copyright notices (OFL-1.1 section 2).
  install -Dm644 assets/fonts/README.md "$pkgdir/usr/share/licenses/$pkgname/README-fonts.md"
}
