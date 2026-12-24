# Maintainer: federico.cerruti <cerruti.federico@gmail.com>

pkgname=aurora-media-player
pkgver=0.4.1
pkgrel=1
# Upstream stopped tagging releases after v0.1.3; this is the "release 0.4.1" commit
_commit=0eab5ab58c59fd05ba2c9d2b6824350b0e2d914b
_appid=io.github.daniacosta_dev.AuroraMediaPlayer
pkgdesc='Modern media player for GNOME, built with GTK4, libadwaita and mpv'
arch=('x86_64')
url='https://github.com/daniacosta-dev/auroramediaplayer'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'curl'
  'ffmpeg'
  'glib2'
  'glibc'
  'gtk4'
  'hicolor-icon-theme'
  'libadwaita'
  'libgcc'
  'mpv'
  'pango'
)
makedepends=('cargo' 'glib2-devel' 'libplacebo')
optdepends=('yt-dlp: play YouTube, Twitch and other online media URLs')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('eba5e960201768c3efa820311e76a3420af3d4dfd3026c95a0d1aef7d61ca8e9')

prepare() {
  cd "auroramediaplayer-$_commit"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "auroramediaplayer-$_commit"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "auroramediaplayer-$_commit"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "auroramediaplayer-$_commit"
  install -Dm755 target/release/aurora-media -t "$pkgdir/usr/bin/"
  install -Dm644 "data/$_appid.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "data/$_appid.metainfo.xml" -t "$pkgdir/usr/share/metainfo/"
  install -Dm644 "data/icons/hicolor/scalable/apps/$_appid.svg" \
    -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
}
