# Maintainer: Justus Zorn

# The desktop app of Peerlark, the new name of Weft. This release still has
# the old name in it: the program is weft-desktop (and peerlark-desktop, a
# symlink), the service weft-service. Updated after the package peerlark.
pkgname=peerlark-desktop
_name=weft
pkgver=0.3.3
pkgrel=1
pkgdesc='Desktop app for the Peerlark (formerly Weft) overlay network: a window and an icon in the panel'
arch=('x86_64' 'aarch64')
url='https://github.com/justusjz/weft'
license=('Apache-2.0' 'OFL-1.1')
# most of them are opened when the window starts, with X11 or with Wayland
depends=("peerlark>=$pkgver" 'glibc' 'libgcc' 'hicolor-icon-theme' 'libglvnd' 'libx11'
         'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'wayland')
makedepends=('cargo')
optdepends=('polkit: manage networks with an administrator'"'"'s password'
            'xdg-desktop-portal: choose a file to import')
install=$pkgname.install
backup=('etc/xdg/autostart/dev.nefario.weft.tray.desktop')
# as for peerlark: the app contains its code too
options=('!lto' '!debug')
source=("peerlark-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f272534482c2c36844f1e4c84ded2a10d6b62ce020fe542133bece71b1b0201d')

prepare() {
  cd "$_name-$pkgver/desktop"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_name-$pkgver/desktop"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  unset CFLAGS CXXFLAGS
  cargo build --frozen --release
}

check() {
  cd "$_name-$pkgver/desktop"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  unset CFLAGS CXXFLAGS
  cargo test --frozen --release
}

package() {
  cd "$_name-$pkgver"
  desktop/linux/install.sh --no-weft "$pkgdir"
  ln -s weft-desktop "$pkgdir/usr/bin/peerlark-desktop"
  install -Dm644 docs/desktop.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 desktop/assets/fonts/LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/Inter-LICENSE.txt"
}
