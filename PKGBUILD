# Maintainer: Ry2X <45420571+ry2x@users.noreply.github.com>

pkgname=hyprbind
_pkgname=HyprBind
pkgver=0.2.0
pkgrel=1
pkgdesc="A GUI to display Hyprland keybindings"
arch=('x86_64' 'aarch64')
url="https://github.com/ry2x/HyprBind"
license=('MIT AND ISC')
depends=('glibc' 'libgcc' 'hyprland' 'libxkbcommon' 'wayland' 'libglvnd' 'fontconfig')
makedepends=('rust' 'cargo' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('e6b2ec729338aef8146abfe83ed14062dc66cefc976ca08a7966fa1b2b43e7d6')

prepare() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=${DBGSRCDIR:-/usr/src/debug}/$pkgname"
  cargo build --frozen --release
}

check() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 "target/release/$_pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "assets/icons/hyprbind.png" "$pkgdir/usr/share/pixmaps/$pkgname.png"
  install -Dm644 "PKGBUILD/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" licenses/LICENSE-*
}
