# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
pkgname=rust-anything
pkgver=6.0.0
pkgrel=1
pkgdesc='Incrementally port applications to Rust and verify them against recorded behavior'
arch=('x86_64' 'aarch64')
url='https://github.com/erkamyaman/rust-anything'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'procps-ng')
makedepends=('rust>=1:1.97')
# Rust's linker cannot read GCC LTO objects from the bundled Tree-sitter parsers.
options=('!lto')
conflicts=('rust-anything-bin')
optdepends=(
  'rust>=1:1.97: build Rust ports and run gate checks with Cargo, rustfmt, and Clippy'
  'nodejs>=22.6: record JavaScript and TypeScript behavior'
  'python>=3.9: run the Python and C recording and replay harnesses'
  'gcc: compile C originals for recording'
  'go>=2:1.22: record Go behavior'
  'ruby>=3: record Ruby behavior'
  'java-environment>=17: provide the JDK for Java and Kotlin workflows'
  'kotlin: compile Kotlin originals for recording and replay'
  'php>=8: run PHP recording and replay with the FFI extension enabled'
  'dotnet-sdk: build and run the C# harness'
  'powershell-bin>=7.4: run the PowerShell harness'
  'rust-wasm: provide the wasm32-unknown-unknown target for the Arch Rust toolchain'
  'wasm-bindgen: build WebAssembly bindings with the exact version from Cargo.lock'
  'android-tools: provide adb for Android on-device recording and diffing'
  'git: include repository commit hashes in audit log entries'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3713ca50c83950478e3cb3dbf0022f9e918894599448ae654192f6dce88cc811')

prepare() {
  cd "$pkgname-$pkgver"
  CARGO_HOME="$srcdir/cargo" cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

_cargo() {
  cd "$pkgname-$pkgver"
  local -x CARGO_HOME="$srcdir/cargo"
  local -x RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/debug/$pkgname"
  local -x CFLAGS="${CFLAGS:-} -ffile-prefix-map=$srcdir=/usr/src/debug/$pkgname"
  cargo "$@"
}

build() {
  _cargo build --frozen --release
}

check() {
  _cargo test --frozen --release --lib
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/rust-anything "$pkgdir/usr/bin/rust-anything"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
}
