# Maintainer: Justus Zorn

# The AUR package, built from the release's source. Copy this file and
# peerlark-server.install into the AUR repository for each release, update
# pkgver and the checksum, and regenerate .SRCINFO there (makepkg
# --printsrcinfo > .SRCINFO). Not for 0.3.3 and older.

pkgname=peerlark-server
_name=peerlark
pkgver=0.3.4
pkgrel=1
pkgdesc='Enrollment server for the Peerlark (formerly Weft) overlay network, with a web interface and a lighthouse'
arch=('x86_64' 'aarch64')
url='https://github.com/justusjz/peerlark'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'nodejs' 'npm')
optdepends=('caddy: reverse proxy that gets TLS certificates by itself')
backup=('etc/peerlark/server.env')
install=peerlark-server.install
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
  cd web
  npm ci --no-audit --no-fund --cache "$srcdir/npm-cache"
}

build() {
  cd "$_name-$pkgver"
  (cd web && npm run build)
  # build.rs embeds the built web interface instead of building it itself
  # (with npm, from the network)
  export WEFT_WEB_DIST="$PWD/web/dist"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # The vendored C crypto (eFrodoKEM, HQC, sntrup) is built with its own
  # flags from build.rs, the same as in CI, where its constant-time behavior
  # is checked (scripts/constant-time.sh). makepkg's flags would change that
  # code.
  unset CFLAGS CXXFLAGS
  # Never --all-features: insecure-test-mode is a feature, and must not be in
  # a real build.
  cargo build --frozen --release --features server --bin peerlark-server
}

check() {
  cd "$_name-$pkgver"
  export WEFT_WEB_DIST="$PWD/web/dist"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  unset CFLAGS CXXFLAGS
  cargo test --frozen --release --features server
}

package() {
  cd "$_name-$pkgver"
  install -Dm755 target/release/peerlark-server "$pkgdir/usr/bin/peerlark-server"
  # the name from before the rename, for scripts that have it
  ln -s peerlark-server "$pkgdir/usr/bin/weft-server"
  install -Dm644 dist/systemd/peerlark-server.service -t "$pkgdir/usr/lib/systemd/system/"
  # also for the secret that encrypts the CA key: only root's
  install -dm700 "$pkgdir/etc/peerlark"
  install -Dm600 dist/linux/peerlark-server.env "$pkgdir/etc/peerlark/server.env"
  install -Dm644 docs/enrollment-server.md docs/enrollment.md \
    -t "$pkgdir/usr/share/doc/$pkgname/"
}
