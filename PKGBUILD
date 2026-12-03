# Maintainer: routakone <19749055+routakone@users.noreply.github.com>

pkgname=xaskpass
pkgdesc="A lightweight passphrase dialog for Wayland and X11"
url="https://github.com/routakone/xaskpass.git"
pkgver=3.0.1
pkgrel=1
arch=('x86_64')
license=('Apache-2.0')
makedepends=('git' 'cargo' 'clang')
depends=(libxcb pango cairo libxkbcommon libxkbcommon-x11 fontconfig glib2)
source=("$pkgname-$pkgver::git+$url#tag=v${pkgver}")
sha256sums=('3d94c5e13dd5b9df3317d6d6f0ec248626d96e4449799b7b6e191de580c23b4c')
options=(strip)

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target  "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  [ -d manout ] || mkdir manout
  export RUSTUP_TOOLCHAIN=stable
  XASKPASS_BUILDDIR=manout cargo build --release --locked --target-dir target --frozen
}

check() {
  cd "$pkgname-$pkgver"

  local version
  version=$(./target/release/xaskpass --version)
  [ "$version" = "$pkgname $pkgver" ]

  export RUSTUP_TOOLCHAIN=stable
  cargo test --release --locked --target-dir target --frozen
}

package() {
  cd "$pkgname-$pkgver"
  local outdir=manout
  install -D -m755 target/release/xaskpass "$pkgdir"/usr/bin/xaskpass
  install -D -m644 xaskpass.default.toml "$pkgdir/etc/xdg/xaskpass/xaskpass.default.toml"
  install -D -m644 "$outdir"/xaskpass.man "$pkgdir/usr/share/man/man1/xaskpass.1"
}
