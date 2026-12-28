# Maintainer: Justus Zorn

# The AUR package, built from the release's source. Copy this file and
# peerlark.install into the AUR repository for each release, update pkgver and
# the checksum, and regenerate .SRCINFO there (makepkg --printsrcinfo >
# .SRCINFO). 0.3.3 and older need the package() of their own tag's file.

pkgname=peerlark
_name=peerlark
pkgver=0.3.4
pkgrel=1
pkgdesc='Post-quantum overlay network: a mesh VPN with certificates, relays and a firewall (formerly Weft)'
arch=('x86_64' 'aarch64')
url='https://github.com/justusjz/peerlark'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
# weft-vpn is this package's old name; "weft" is an unrelated waveform viewer,
# which also installs /usr/bin/weft
provides=("weft-vpn=$pkgver")
replaces=('weft-vpn')
conflicts=('weft-vpn' 'weft' 'weft-bin')
install=$pkgname.install
# Link-time optimization would let the compiler see across the vendored C
# crypto's separate files, which defeats the optimization blockers that keep
# it constant-time (see build()).
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e908f0a0ed75a6aed59d60501517aedab2dee73bb1f2fe2881c543d8eba31d62')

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
  install -Dm755 target/release/peerlark "$pkgdir/usr/bin/peerlark"
  install -Dm644 dist/systemd/peerlark@.service -t "$pkgdir/usr/lib/systemd/system/"
  # the names from before the rename, for scripts and units that have them
  ln -s peerlark "$pkgdir/usr/bin/weft"
  ln -s peerlark@.service "$pkgdir/usr/lib/systemd/system/weft@.service"
  install -Dm644 README.md docs/configuration.md docs/wire-format.md \
    -t "$pkgdir/usr/share/doc/$pkgname/"
  # one directory per network (see peerlark@.service): peerlark enroll's in
  # /var/lib/peerlark, those made by hand in /etc/peerlark
  install -dm700 "$pkgdir/etc/peerlark" "$pkgdir/var/lib/peerlark"
  # moves the links of networks enabled as weft@<name>, see peerlark.install
  install -Dm755 dist/linux/installed.sh "$pkgdir/usr/lib/peerlark/installed.sh"
}
