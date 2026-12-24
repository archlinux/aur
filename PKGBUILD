# Maintainer: rellit <https://github.com/rellit>
#
# Source of the AUR package strax: builds a tagged release from source.
# .github/workflows/publish.yml publishes it after each release with
# packaging/aur/publish.sh, which fills in pkgver, pkgrel and the checksum.
# Change the package here, not on the AUR.

pkgname=strax
pkgver=0.6.0
pkgrel=1
pkgdesc='Lean text editor that starts in under 150 ms'
arch=('x86_64' 'aarch64')
url='https://github.com/rellit/strax'
# Strax is MIT; the bundled font JetBrains Mono is OFL-1.1.
license=('MIT' 'OFL-1.1')
# The program links only glibc and libgcc; it loads the X11 or Wayland
# libraries at run time.
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'libxrandr'
  'wayland'
)
# clang and wasm-ld compile the syntax grammars to WebAssembly; cmake runs
# in the build script of wasmtime-c-api-impl, which tree-sitter pulls in.
# rust-wasm is Rust's WebAssembly target for the extensions (the hex view);
# with rustup, prepare() adds the target instead.
makedepends=('cargo' 'clang' 'cmake' 'lld' 'rust-wasm')
optdepends=(
  'vulkan-icd-loader: GPU renderer (--renderer gpu)'
  'xdg-desktop-portal: open and save dialogs'
)
# The release profile strips the program itself; makepkg's LTO flags would
# reach the C code the build compiles.
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d81322f0b09a7fe9267a10aa411fe522adf43425691d89df192b064cedad8eb6')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  # The grammar crates, whose C sources build-grammars compiles.
  cargo fetch --locked --manifest-path grammars/Cargo.toml
  if command -v rustup > /dev/null; then
    rustup target add wasm32-unknown-unknown
  fi
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_NET_OFFLINE=true
  # The archive has no git history; the About dialog names the tag.
  export STRAX_COMMIT="v$pkgver"
  cargo build --frozen --release -p strax-app
  cargo xtask build-grammars --out target/grammars
  cargo xtask build-extensions --out target/extensions
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen -p strax-core
}

package() {
  cd "$pkgname-$pkgver"
  # /usr/bin/strax finds its grammars and extensions in ../share/strax.
  install -Dm755 target/release/strax "$pkgdir/usr/bin/strax"
  install -d "$pkgdir/usr/share/strax"
  cp -r target/grammars target/extensions "$pkgdir/usr/share/strax/"
  find "$pkgdir/usr/share/strax" -type f -exec chmod 644 {} +
  install -Dm644 -t "$pkgdir/usr/share/applications" assets/linux/strax.desktop
  for icon in assets/icon/hicolor/*/apps/strax.*; do
    install -Dm644 "$icon" "$pkgdir/usr/share/icons/${icon#assets/icon/}"
  done
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE crates/strax-app/fonts/OFL.txt
}
