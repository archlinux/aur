# Maintainer: hronro <hronro@gmail.com>
#
# Builds NativeWarden's Linux app and the nw command-line client from the source of a
# released version. This file is made by linux/packaging/package.sh --pkgbuild, which fills
# in the version from core/Cargo.toml; a release fills in the checksum of its source.
pkgname=nativewarden
pkgver=0.1.5
pkgrel=1
pkgdesc='Unofficial client for Bitwarden and Vaultwarden: desktop app and nw command-line client'
arch=('x86_64' 'aarch64')
url='https://github.com/hronro/nativewarden'
license=('GPL-3.0-or-later')
depends=('gtk4' 'libadwaita' 'pango' 'cairo' 'glib2' 'glibc' 'gcc-libs' 'hicolor-icon-theme')
makedepends=('cargo')
optdepends=('openssh: use the SSH keys in the vault with ssh'
            'xdg-desktop-portal: read an authenticator key from a QR code on the screen')
# The core has code in C among its dependencies, which does not link with makepkg's LTO flags.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('91298124891cb4cea173721b5b0b13638add5f1b26cdcbfd476ddba5cb3df827')

prepare() {
  cd "$pkgname-$pkgver/core"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$pkgname-$pkgver/core"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p nw-linux -p nw-cli
}

package() {
  cd "$pkgname-$pkgver"
  NW_BUILT=core/target/release DESTDIR="$pkgdir" linux/install.sh /usr
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
