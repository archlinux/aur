# Maintainer: auscaster <oss@0state.com>
pkgname=runx
pkgver=0.12.0
pkgrel=1
pkgdesc="Native governed runtime for agent skills, tools, workflows, and packets."
arch=('x86_64' 'aarch64')
url="https://runx.ai"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'nodejs' 'pnpm')
conflicts=('runx-bin')
# The release profile strips symbols, so a debug package would be empty, and
# full debug info makes the whole-program link exceed 7 GB. rustc links with
# lld, which cannot read the GCC LTO objects that makepkg's lto option makes of
# the bundled C libraries (sqlite, zstd, ring).
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/runxhq/runx/archive/cbc44f6ccc2e7e3b822437083b5bda288ce21cf0.tar.gz")
sha256sums=('c297b0ba0ddf2611debdd3979fbf77b8ae6df3f9882abfe596cd9e04d8d6e03a')

prepare() {
  cd "runx-cbc44f6ccc2e7e3b822437083b5bda288ce21cf0"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --manifest-path crates/Cargo.toml --target "$(rustc -vV | sed -n 's/host: //p')"
  pnpm install --frozen-lockfile --filter ./apps/app
}

build() {
  cd "runx-cbc44f6ccc2e7e3b822437083b5bda288ce21cf0"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # runx carries the app it serves.
  pnpm --dir apps/app build
  export RUNX_APP_DIR="$PWD/apps/app/dist"
  cargo build --frozen --release --manifest-path crates/Cargo.toml -p runx-cli -p runx-js-worker
}

package() {
  cd "runx-cbc44f6ccc2e7e3b822437083b5bda288ce21cf0"
  install -Dm755 target/release/runx "$pkgdir/usr/bin/runx"
  install -Dm755 target/release/runx-js-worker "$pkgdir/usr/bin/runx-js-worker"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
