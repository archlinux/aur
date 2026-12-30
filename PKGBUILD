# Maintainer: Nikolas Koesling <nikolas@koesling.info>

pkgname=ncfuse
pkgver=0.4.1
pkgrel=1
pkgdesc='Nextcloud FUSE client: on-demand download, offline pinning and two-way sync'
arch=('x86_64' 'aarch64')
url='https://gitlab.com/nikolask-source-apps/ncfuse'
license=('GPL-3.0-only')
depends=('fuse3' 'glibc' 'libgcc' 'systemd')
makedepends=('cargo' 'git')
optdepends=(
  'kwallet: keyring for the app password (or another Secret Service provider)'
  'xdg-utils: "Open folder" in the tray applet'
  'ncfuse-status: state window of the tray applet (left click)'
  'ncfuse-dolphin: Dolphin context menu and sync state emblems'
)
# GCC LTO objects (bundled SQLite via cc) cannot be linked by rust-lld.
options=('!lto')
source=("git+https://gitlab.com/nikolask-source-apps/ncfuse.git#tag=v${pkgver}")
sha256sums=('SKIP')

prepare() {
  cd ncfuse
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd ncfuse
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p ncfuse
  mkdir -p "$srcdir/completions"
  target/release/ncfuse completions bash > "$srcdir/completions/ncfuse"
  target/release/ncfuse completions zsh > "$srcdir/completions/_ncfuse"
  target/release/ncfuse completions fish > "$srcdir/completions/ncfuse.fish"
  target/release/ncfuse manpages "$srcdir/man"
}

check() {
  cd ncfuse
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Unit tests only; the live tests need a Nextcloud account (ignored).
  cargo test --frozen --release --workspace
}

package() {
  cd ncfuse
  install -Dm755 target/release/ncfuse "$pkgdir/usr/bin/ncfuse"
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" \
    contrib/systemd/ncfuse@.service \
    contrib/systemd/ncfuse-headless@.service \
    contrib/systemd/ncfuse-applet.service
  install -Dm644 contrib/ncfuse.desktop \
    "$pkgdir/usr/share/applications/ncfuse.desktop"
  install -Dm644 "$srcdir/completions/ncfuse" \
    "$pkgdir/usr/share/bash-completion/completions/ncfuse"
  install -Dm644 "$srcdir/completions/_ncfuse" \
    "$pkgdir/usr/share/zsh/site-functions/_ncfuse"
  install -Dm644 "$srcdir/completions/ncfuse.fish" \
    "$pkgdir/usr/share/fish/vendor_completions.d/ncfuse.fish"
  install -Dm644 -t "$pkgdir/usr/share/man/man1" "$srcdir/man/"*.1
  install -Dm644 contrib/config.example.toml \
    "$pkgdir/usr/share/doc/$pkgname/config.example.toml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
