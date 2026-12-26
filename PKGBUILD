# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
pkgname=rust-anything-bin
pkgver=6.4.0
pkgrel=1
pkgdesc='Incrementally port applications to Rust and verify them against recorded behavior'
arch=('x86_64' 'aarch64')
url='https://github.com/erkamyaman/rust-anything'
license=('MIT')
depends=('glibc>=2.34' 'libgcc' 'procps-ng')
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
provides=("rust-anything=$pkgver")
conflicts=('rust-anything')
options=('!strip' '!debug')
_asset="rust-anything-v${pkgver}"
_release="$url/releases/download/v$pkgver"
source_x86_64=("$_release/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_release/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('bbf569b887b68f2d213bddf6865c844d3970a5fe105dd3f52177f82f7c9284ad')
sha256sums_aarch64=('de5f932cfda2c6d484db17048ef7619d329b3acbfea3952c6f30c86d55338e12')

package() {
  cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
  install -Dm755 rust-anything "$pkgdir/usr/bin/rust-anything"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
}
