# Maintainer: Justus Zorn

# The AUR package of the desktop app, built from the release's source. Copy
# this file and peerlark-desktop.install into the AUR repository for each
# release, after the package peerlark: update pkgver and the checksum, and
# regenerate .SRCINFO there (makepkg --printsrcinfo > .SRCINFO). Not for
# 0.3.3 and older.
pkgname=peerlark-desktop
_name=peerlark
pkgver=0.3.4
pkgrel=1
pkgdesc='Desktop app for the Peerlark (formerly Weft) overlay network: a window and an icon in the panel'
arch=('x86_64' 'aarch64')
url='https://github.com/justusjz/peerlark'
license=('Apache-2.0' 'OFL-1.1')
# most of them are opened when the window starts, with X11 or with Wayland
depends=("peerlark>=$pkgver" 'glibc' 'libgcc' 'hicolor-icon-theme' 'libglvnd' 'libx11'
         'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'wayland')
makedepends=('cargo')
optdepends=('polkit: manage networks with an administrator'"'"'s password'
            'xdg-desktop-portal: choose a file to import')
install=$pkgname.install
backup=('etc/xdg/autostart/dev.peerlark.Peerlark.tray.desktop')
# as for peerlark: the app contains its code too
options=('!lto' '!debug')
source=("peerlark-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e908f0a0ed75a6aed59d60501517aedab2dee73bb1f2fe2881c543d8eba31d62')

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
  desktop/linux/install.sh --no-peerlark "$pkgdir"
  install -Dm644 docs/desktop.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 desktop/assets/fonts/LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/Inter-LICENSE.txt"
}
