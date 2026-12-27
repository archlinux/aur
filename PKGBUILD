# Maintainer: Justus Zorn

# Peerlark is the new name of Weft. This release still has the old name in
# it: the command is weft-server (and peerlark-server, a symlink), its
# directory /var/lib/weft-server, and its settings WEFT_SERVER_*.
pkgname=peerlark-server
_name=weft
pkgver=0.3.3
pkgrel=1
pkgdesc='Enrollment server for the Peerlark (formerly Weft) overlay network, with a web interface and a lighthouse'
arch=('x86_64' 'aarch64')
url='https://github.com/justusjz/weft'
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
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'peerlark-server.service'
        'server.env')
sha256sums=('f272534482c2c36844f1e4c84ded2a10d6b62ce020fe542133bece71b1b0201d'
            '6e59be7ee47db15f705be26ad98f3837912c91ea726bd8a7a15c65f8ee3a3624'
            '66e65a0881c08228ef3ef36c0df960827f5106c324143d77de083dfe9599ac1b')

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
  cargo build --frozen --release --features server --bin weft-server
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
  install -Dm755 target/release/weft-server "$pkgdir/usr/bin/weft-server"
  ln -s weft-server "$pkgdir/usr/bin/peerlark-server"
  install -Dm644 "$srcdir/peerlark-server.service" -t "$pkgdir/usr/lib/systemd/system/"
  # also for the secret that encrypts the CA key: only root's
  install -dm700 "$pkgdir/etc/peerlark"
  install -Dm600 "$srcdir/server.env" -t "$pkgdir/etc/peerlark/"
  install -Dm644 docs/enrollment-server.md docs/enrollment.md \
    -t "$pkgdir/usr/share/doc/$pkgname/"
}
