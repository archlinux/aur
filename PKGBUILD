# Maintainer: birdayz <https://github.com/birdayz>
# AUR package bruh-git: builds the latest main branch from source.
# Sibling: bruh-bin (the prebuilt release binaries).
pkgname=bruh-git
pkgver=0.1.0.r0.g0000000
pkgrel=1
pkgdesc='A coding agent: terminal UI, web UI, script mode and MCP, for many model providers (git main)'
arch=('x86_64' 'aarch64')
url='https://github.com/birdayz/bruh'
license=('MIT')
depends=('gcc-libs' 'glibc' 'openssl')
makedepends=('git' 'cargo' 'clang')
optdepends=('firefox: the browser tool'
            'ripgrep: fast search from the shell tool')
provides=('bruh')
conflicts=('bruh' 'bruh-bin')
options=('!lto' '!debug')
source=("bruh::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd bruh
  local version
  version=$(sed -n '/^\[workspace.package\]/,/^\[/s/^version = "\(.*\)"/\1/p' Cargo.toml)
  printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd bruh
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd bruh
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  BRUH_BUILD_COMMIT=$(git rev-parse HEAD) cargo build --frozen --release --bin bruh
}

package() {
  cd bruh
  install -Dm755 target/release/bruh "$pkgdir/usr/bin/bruh"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  cp -R skills "$pkgdir/usr/share/doc/$pkgname/skills"
}
