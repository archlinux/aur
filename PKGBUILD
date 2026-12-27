# Maintainer: ALIBI Ghazi <123127137+GhaziAlibi@users.noreply.github.com>
pkgname=deskstream
pkgver=0.1.12
pkgrel=1
pkgdesc='Share your screen to a browser at a high frame rate, through your own server'
arch=('x86_64')
url='https://github.com/GhaziAlibi/Deskstream'
license=('MIT')
depends=('ffmpeg' 'glibc' 'libdrm' 'libgcc' 'libpipewire' 'libva' 'opus' 'pipewire' 'sdl3')
makedepends=('cargo' 'libglvnd')
optdepends=('xdg-desktop-portal: capture the screen on Wayland, with the backend of your desktop'
            'xdg-utils: open another machine with "deskstream view"')
# The C parts do not link with makepkg's LTO, and the program has no symbols for a debug package.
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ba0aa14512da8e22612d1d8d71d3002650c585694f1899a8ee2df861c974bb99')

prepare() {
  cd "Deskstream-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "Deskstream-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  DESKSTREAM_VERSION=$pkgver cargo build --frozen --release -p client -p viewer
}

check() {
  cd "Deskstream-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release -p client -p media -p net -p viewer -p wire
}

package() {
  cd "Deskstream-$pkgver"
  install -Dm755 target/release/deskstream target/release/deskstream-view -t "$pkgdir/usr/bin/"
  sed 's|/usr/local/bin/|/usr/bin/|; /^# systemd user unit/d' deploy/deskstream.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/deskstream.service"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
