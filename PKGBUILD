# Maintainer: Justus Zorn

# Peerlark is the new name of Weft. This release still has the old name in
# it: the command is weft (and peerlark, a symlink), the unit weft@.service.
pkgname=peerlark
_name=weft
pkgver=0.3.3
pkgrel=1
pkgdesc='Post-quantum overlay network: a mesh VPN with certificates, relays and a firewall (formerly Weft)'
arch=('x86_64' 'aarch64')
url='https://github.com/justusjz/weft'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
# weft-vpn is this package's old name; "weft" is an unrelated waveform viewer,
# which also installs /usr/bin/weft
provides=("weft-vpn=$pkgver")
replaces=('weft-vpn')
conflicts=('weft-vpn' 'weft' 'weft-bin')
# Link-time optimization would let the compiler see across the vendored C
# crypto's separate files, which defeats the optimization blockers that keep
# it constant-time (see build()).
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f272534482c2c36844f1e4c84ded2a10d6b62ce020fe542133bece71b1b0201d')

prepare() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # The vendored C crypto (eFrodoKEM, HQC, sntrup) is built with its own
  # flags from build.rs, the same as in CI, where its constant-time behavior
  # is checked (scripts/constant-time.sh). makepkg's flags would change that
  # code.
  unset CFLAGS CXXFLAGS
  # Never --all-features: insecure-test-mode is a feature, and must not be in
  # a real build.
  cargo build --frozen --release
}

check() {
  cd "$_name-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  unset CFLAGS CXXFLAGS
  cargo test --frozen --release
}

package() {
  cd "$_name-$pkgver"
  install -Dm755 target/release/weft "$pkgdir/usr/bin/weft"
  ln -s weft "$pkgdir/usr/bin/peerlark"
  install -Dm644 dist/systemd/weft@.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 README.md docs/configuration.md docs/wire-format.md \
    -t "$pkgdir/usr/share/doc/$pkgname/"
  # one directory per network (see weft@.service): weft enroll's in
  # /var/lib/weft, those made by hand in /etc/weft
  install -dm700 "$pkgdir/etc/weft" "$pkgdir/var/lib/weft"
}
