# Maintainer: Dusan Borovcanin <borovcanindusan1@gmail.com>

# Built from the tagged source; `rn-launcher-bin` repackages the same
# release's binaries. Plain `rn` on the AUR is an unrelated file renamer that
# also installs /usr/bin/rn, hence the name and the conflict.
#
# packaging/aur/publish.sh rewrites pkgver, pkgrel and the checksums.

pkgname=rn-launcher
_pkgname=rn
pkgver=1.0.0
pkgrel=1
pkgdesc="A small launcher for sway and other wlroots compositors"
arch=('x86_64' 'aarch64')
url="https://github.com/dborovcanin/rn"
license=('Apache-2.0')
# The libraries readelf -d lists, and wl-clipboard for the clipboard history.
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'gtk4-layer-shell' 'libgcc'
  'pango' 'wl-clipboard')
makedepends=('cargo')
optdepends=(
  'xdg-utils: open files and links'
  'curl: weather and favicons'
  'libnotify: reminders, and notifications when a script fails'
  'foot: default terminal for files and folders'
)
# makepkg's -flto would compile the bundled SQLite to GCC bytecode, which the
# Rust link cannot read. The release profile already strips.
options=('!lto' '!debug')
conflicts=('rn' 'rn-bin')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('19e41560bc9b04a8ece3a00d6963e02edec27fc451692214849c91d6bf6ab141')

prepare() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Unit tests only: the end-to-end tests start a headless sway.
  cargo test --frozen --release --lib --bins
}

package() {
  cd "$_pkgname-$pkgver"
  # CARGO=true: build() has already made the binaries.
  make install CARGO=true DESTDIR="$pkgdir" PREFIX=/usr
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname" README.md config.example.toml
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
