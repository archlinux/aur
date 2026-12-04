# Maintainer: smiley <smiley@archlinux.org>

pkgname=cosmic-ext-applet-now-playing
pkgver=0.2.2
pkgrel=1
pkgdesc='Now Playing applet for the COSMIC desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/cosmic-ext-orbit/cosmic-ext-applet-now-playing'
license=('GPL-3.0-only')
options=('!lto')
depends=(
  'cosmic-panel'
  'dbus'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxkbcommon'
)
makedepends=(
  'cargo'
  'git'
  'just'
  'pkgconf'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
conflicts=('cosmic-ext-applet-now-playing-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('669b32cd892da4581d5f2bc6951a903aa4ab97a295f2276e760733b3a8c75722')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  just build-release --frozen
}

check() {
  cd "$pkgname-$pkgver"
  appstreamcli validate --no-net res/com.github.DiegoMMR.CosmicExtAppletNowPlaying.metainfo.xml
  desktop-file-validate res/com.github.DiegoMMR.CosmicExtAppletNowPlaying.desktop
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/cosmic-ext-applet-now-playing \
    "$pkgdir/usr/bin/cosmic-ext-applet-now-playing"
  install -Dm644 res/com.github.DiegoMMR.CosmicExtAppletNowPlaying.desktop \
    "$pkgdir/usr/share/applications/com.github.DiegoMMR.CosmicExtAppletNowPlaying.desktop"
  install -Dm644 res/com.github.DiegoMMR.CosmicExtAppletNowPlaying.metainfo.xml \
    "$pkgdir/usr/share/metainfo/com.github.DiegoMMR.CosmicExtAppletNowPlaying.metainfo.xml"
  for size in res/icons/hicolor/*/; do
    size=$(basename "$size")
    install -Dm644 "res/icons/hicolor/$size/apps/com.github.DiegoMMR.CosmicExtAppletNowPlaying.svg" \
      "$pkgdir/usr/share/icons/hicolor/$size/apps/com.github.DiegoMMR.CosmicExtAppletNowPlaying.svg"
  done
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
