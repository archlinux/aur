# Maintainer: ALIBI Ghazi <123127137+GhaziAlibi@users.noreply.github.com>
pkgname=deskstream-view
pkgver=0.1.33
pkgrel=1
pkgdesc='Watch and control computers shared with Deskstream, in a window without a browser'
arch=('x86_64')
url='https://github.com/GhaziAlibi/Deskstream'
license=('MIT')
depends=('ffmpeg' 'glibc' 'libgcc' 'libva' 'opus' 'sdl3')
makedepends=('cargo')
# Until then, it was part of that package.
conflicts=('deskstream<0.1.33')
# The C part does not link with makepkg's LTO, and the program has no symbols for a debug package.
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9d894af89b253c08499c452124dd0ca415cd9681d4980ee7ea728630f810c8ef')

prepare() {
  cd "Deskstream-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "Deskstream-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  DESKSTREAM_VERSION=$pkgver cargo build --frozen --release -p viewer
}

check() {
  cd "Deskstream-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release -p look -p net -p viewer -p wire
}

package() {
  cd "Deskstream-$pkgver"
  install -Dm755 target/release/deskstream-view -t "$pkgdir/usr/bin/"
  install -Dm644 deploy/deskstream-view.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 deploy/deskstream.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/deskstream-view.svg"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 docs/desktop-viewer.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
