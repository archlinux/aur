# Maintainer: Marco Ziliani (rylos)
#
# Face authentication for Linux in pure Rust: an IR camera daemon (ryfaced), a PAM
# module and a CLI. Installing never edits PAM: run `ryface setup` afterwards.

pkgname=ryface
pkgver=1.0.0
pkgrel=1
pkgdesc='Windows Hello-style face login in pure Rust: IR liveness, neural recognition on the CPU (replaces howdy)'
arch=(x86_64 aarch64)
url='https://github.com/rylos/ryface'
license=('MIT OR Apache-2.0')
depends=(pam dbus polkit libgcc glibc)
makedepends=(cargo)
optdepends=('systemd: sandboxed service unit, sysusers and tmpfiles')
provides=(ryface)
conflicts=(ryface-git)
install=ryface.install
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6f086877d7c3483deb6638ea4cf817d0d90645e8b7e1fd2c7c104d5bc5c1f43f')

# PORTABLE_CPU (e.g. x86-64-v3) replaces the native CPU flags of makepkg.conf, so one
# package runs on every machine of that level instead of only on the CPU it was built on.
_portable_flags() {
  local cpu=${PORTABLE_CPU:-}
  [[ -n $cpu ]] || return 0
  CFLAGS=${CFLAGS//-march=native/-march=$cpu}
  CFLAGS=${CFLAGS//-mtune=native/-mtune=generic}
  RUSTFLAGS=${RUSTFLAGS//target-cpu=native/target-cpu=$cpu}
  export CFLAGS RUSTFLAGS
}

# rustup users without a default toolchain: pick stable explicitly (rustup installs it if
# missing); with the plain `rust` package the variable is ignored.
_rust_env() {
  export RUSTUP_TOOLCHAIN=stable
}

prepare() {
  _rust_env
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  _rust_env
  _portable_flags
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p ryface -p ryfaced -p pam_ryface
}

check() {
  _rust_env
  _portable_flags
  cd "$pkgname-$pkgver"
  # two jobs: test binaries are linked with LTO in parallel otherwise, which needs more
  # memory than many machines (and CI runners) have
  cargo test --frozen --release --workspace --jobs 2
}

package() {
  _rust_env
  cd "$pkgname-$pkgver"
  cargo xtask install --prefix /usr --destdir "$pkgdir" --no-build --systemd yes --pam-configs no
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 models/LICENSE.* models/MODELS.md -t "$pkgdir/usr/share/licenses/$pkgname/models/"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
