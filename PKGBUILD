# Maintainer: CPT-Dawn <ping@cptdawn.dev>
pkgname=vellum-git
pkgver=2.0.3.r11.ge7c5543
pkgrel=1
pkgdesc="Featherweight Wayland wallpaper daemon: 2.5 MiB idle, zero wakeups, smooth transitions, rotation and a TUI (latest main)"
arch=('x86_64' 'aarch64')
url="https://github.com/CPT-Dawn/Vellum"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
provides=('vellum')
conflicts=('vellum' 'vellum-bin')
source=("vellum::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/vellum"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/vellum"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/vellum"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
  bash packaging/gen-docs.sh target/release/vellum target/dist
}

check() {
  cd "$srcdir/vellum"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Unit tests only: the integration suites drive a headless Sway.
  cargo test --frozen --release --workspace --lib --bins
}

package() {
  cd "$srcdir/vellum"
  install -Dm755 target/release/vellum target/release/vellumd -t "$pkgdir/usr/bin"
  install -Dm644 packaging/systemd/vellumd.service -t "$pkgdir/usr/lib/systemd/user"

  install -Dm644 target/dist/completions/vellum.bash \
    "$pkgdir/usr/share/bash-completion/completions/vellum"
  install -Dm644 target/dist/completions/_vellum -t "$pkgdir/usr/share/zsh/site-functions"
  install -Dm644 target/dist/completions/vellum.fish -t "$pkgdir/usr/share/fish/vendor_completions.d"
  install -Dm644 target/dist/man/*.1 -t "$pkgdir/usr/share/man/man1"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname"
}
