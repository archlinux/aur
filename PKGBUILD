# Maintainer: Geno Genov <ggenov@fedoraproject.org>

pkgbase=clipargo
pkgname=(clipargo clipargo-cli)
pkgver=0.1.2
pkgrel=1
pkgdesc='Fast, lightweight clipboard manager for Wayland'
arch=(x86_64 aarch64)
url='https://github.com/genogenov/clipargo'
license=('MIT OR Apache-2.0')
options=(!debug)
makedepends=(cargo glib2 glibc gtk4 gtk4-layer-shell libgcc pango)
source=("$pkgbase-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "THIRD-PARTY-LICENSES-$pkgver.txt::$url/releases/download/v$pkgver/THIRD-PARTY-LICENSES.txt")
sha256sums=('593e1b3ce7256af41c74483a2432a1cb6daffec819a1761a9952eb166af34fd6'
            'a93e5729b3b2dc6db6533da7b36f1db168b6e4365b67bb71bc34cd476677bec7')

prepare() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p clipargod -p clipargo-copy -p clipargo-paste -p clipargo-default-gui
}

check() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --workspace
}

_install_licenses() {
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" "$pkgbase-$pkgver"/LICENSE-{MIT,APACHE}
  install -Dm644 "THIRD-PARTY-LICENSES-$pkgver.txt" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-LICENSES.txt"
}

package_clipargo() {
  pkgdesc='Fast, lightweight clipboard manager for Wayland: history service and popup'
  depends=(glib2 # libglib-2.0.so libgio-2.0.so libgobject-2.0.so
           glibc # libc.so
           gtk4 # libgtk-4.so
           gtk4-layer-shell # libgtk4-layer-shell.so
           libgcc # libgcc_s.so
           pango) # libpango-1.0.so
  optdepends=('clipargo-cli: clipargo-copy and clipargo-paste commands')

  cd "$pkgbase-$pkgver"
  install -Dm755 -t "$pkgdir/usr/bin" \
    target/release/{clipargod,clipargo-default-gui,clipargo-default-gui-ctl}
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" dist/systemd/clipargod.service
  cd ..
  _install_licenses
}

package_clipargo-cli() {
  pkgdesc='Fast clipboard copy and paste commands for Wayland'
  depends=(glibc # libc.so
           libgcc) # libgcc_s.so

  cd "$pkgbase-$pkgver"
  install -Dm755 -t "$pkgdir/usr/bin" target/release/{clipargo-copy,clipargo-paste}
  cd ..
  _install_licenses
}
