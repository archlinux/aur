# Maintainer: Justus Zorn
#
# The AUR package, built from the release's source. Copy this file into the
# AUR repository for each release, update pkgver and the checksum, and
# regenerate .SRCINFO there (makepkg --printsrcinfo > .SRCINFO).

# "weft" on the AUR is an unrelated waveform viewer, which also installs
# /usr/bin/weft
pkgname=weft-vpn
_name=weft
pkgver=0.2.4
pkgrel=1
pkgdesc='Post-quantum overlay network: a mesh VPN with certificates, relays and a firewall'
arch=('x86_64' 'aarch64')
url='https://github.com/justusjz/weft'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
conflicts=('weft' 'weft-bin')
# Link-time optimization would let the compiler see across the vendored C
# crypto's separate files, which defeats the optimization blockers that keep
# it constant-time (see build()).
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2f79be0b44127aff0788b7e7f8ddbd06a1b053b06af4db149db9015d8bc5e8aa')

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
  install -Dm644 dist/systemd/weft@.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 README.md docs/configuration.md docs/wire-format.md \
    -t "$pkgdir/usr/share/doc/$pkgname/"
  # keys live here, one directory per network (see weft@.service)
  install -dm700 "$pkgdir/etc/weft"
}
