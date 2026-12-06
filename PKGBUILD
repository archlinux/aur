# Maintainer: Dmitriy Geels <dmitriy dot geels at gmail dot com>
pkgname=rust-anything-bin
pkgver=5.1.1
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
)
provides=("rust-anything=$pkgver")
conflicts=('rust-anything')
options=('!strip' '!debug')
_asset="rust-anything-v${pkgver}"
_release="$url/releases/download/v$pkgver"
source_x86_64=("$_release/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_release/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('fa95403075923fbd40169f9f02c44771ac674b981e75041affeec607deccf48f')
sha256sums_aarch64=('2d4b565c156699a2eb84b73658001fab8c87f1e8f8b169a90cf47a989a84765a')

package() {
  cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
  install -Dm755 rust-anything "$pkgdir/usr/bin/rust-anything"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
}
