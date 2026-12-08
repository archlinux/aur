# -----------------------------------------------------------------------------
# TEMPLATE — DO NOT PUBLISH AS-IS.
#
# pkgver and sha256sums below are placeholders. At release time
# .github/workflows/release.yml rewrites them with sed (pkgver from the tag,
# sha256sums from the source tarball) before pushing to the AUR.
# pkgver=0.0.0 is deliberate, to make the template nature obvious.
# -----------------------------------------------------------------------------
# Maintainer: Ning Sun <n@sunng.info>
pkgname=tapgres
pkgver=0.3.1
pkgrel=1
pkgdesc="Passively tap a local PostgreSQL port and decode its wire traffic to stdout"
arch=('x86_64' 'aarch64')
url="https://github.com/sunng87/tapgres"
license=('MIT')
conflicts=('tapgres-bin')
provides=('tapgres')
depends=('gcc-libs' 'libpcap')
# `pandoc` is needed to render the man page's Markdown sections to ROFF (see
# examples/gen_manpage.rs). `cargo` builds both the binary and the gen_manpage
# example; the latter is run in package() to emit the manual page. `cmake`
# builds the AWS-LC C library behind rustls' aws-lc-rs crypto provider.
makedepends=('cargo' 'pandoc' 'cmake')
# The GitHub archive tarball extracts to tapgres-$pkgver/ (GitHub strips the
# leading "v" from the tag) and includes Cargo.lock, so --frozen is safe.
source=("$pkgname-$pkgver.tar.gz::https://github.com/sunng87/tapgres/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('07cfdf37a44ce10c21cec64505ab84b313201c9caf6b99c87407921093787a3a')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

# `aws-lc-sys` (pulled in by rustls/tokio-rustls via aws-lc-rs) compiles the
# AWS-LC C library with cmake and the `cc` crate, which inherit CC/CFLAGS from
# the environment. makepkg exports the system hardening flags *and* the user's
# toolchain (e.g. CC=clang) from /etc/makepkg.conf, and that combination has
# broken the crypto backend's native code before (ring: undefined reference to
# `adx_bmi2_available`). Drop them so the C library builds with the same clean
# toolchain as `cargo build`.
build() {
  cd "$pkgname-$pkgver"
  unset CC CXX CFLAGS CXXFLAGS LDFLAGS RUSTFLAGS
  cargo build --frozen --release
  # Build the manpage generator (a dev-dep example) and run it to render the
  # manual page from the current CLI definition. clap_mangen/roff are fetched
  # by `cargo fetch --locked` in prepare().
  cargo build --frozen --release --example gen_manpage
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  ./target/release/examples/gen_manpage "$pkgdir/usr/share/man/man1/tapgres.1"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
