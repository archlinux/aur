# Maintainer: ALIBI Ghazi <123127137+GhaziAlibi@users.noreply.github.com>
pkgname=deskstream
pkgver=0.1.33
pkgrel=1
pkgdesc='Share your screen to a browser at a high frame rate, through your own server'
arch=('x86_64')
url='https://github.com/GhaziAlibi/Deskstream'
license=('MIT')
depends=('ffmpeg' 'glibc' 'libdrm' 'libgcc' 'libglvnd' 'libpipewire' 'libva' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon'
         'libxkbcommon-x11' 'opus' 'pipewire' 'wayland')
makedepends=('cargo')
optdepends=('xdg-desktop-portal: capture the screen on Wayland, with the backend of your desktop'
            'xdg-utils: open another machine with "deskstream view", and links from the window'
            'deskstream-view: watch other computers without a browser'
            'polkit: share the login screen from the window')
# The C parts do not link with makepkg's LTO, and the program has no symbols for a debug package.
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
  DESKSTREAM_VERSION=$pkgver cargo build --frozen --release -p client -p ui
}

check() {
  cd "Deskstream-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release -p client -p look -p media -p net -p ui -p wire
}

package() {
  cd "Deskstream-$pkgver"
  install -Dm755 target/release/deskstream target/release/deskstream-ui -t "$pkgdir/usr/bin/"
  sed 's|/usr/local/bin/|/usr/bin/|; /^# systemd user unit/d' deploy/deskstream.service |
    install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/deskstream.service"
  install -Dm644 deploy/deskstream.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 deploy/deskstream.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/$pkgname/docs/"
}
