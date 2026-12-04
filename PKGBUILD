# Maintainer: smiley <smiley@archlinux.org>

pkgname=cosmic-ext-applet-vigil
pkgver=0.1.2
pkgrel=1
pkgdesc='Screen wake-lock applet for the COSMIC desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/cosmic-ext-orbit/cosmic-ext-applet-vigil'
license=('MPL-2.0')
options=('!lto')
depends=(
  'cosmic-panel'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxkbcommon'
)
makedepends=(
  'cargo'
  'git'
  'just'
)
checkdepends=(
  'appstream'
  'desktop-file-utils'
)
conflicts=('cosmic-ext-applet-vigil-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('1afc29fe4ea3f12cb16920c2e96d7bdc24645447132f6833b9dc23cd03f61b81')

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
  appstreamcli validate --no-net resources/app.metainfo.xml
  desktop-file-validate resources/app.desktop
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/cosmic-ext-applet-vigil "$pkgdir/usr/bin/cosmic-ext-applet-vigil"
  install -Dm644 resources/app.desktop \
    "$pkgdir/usr/share/applications/com.github.bgub.CosmicExtAppletVigil.desktop"
  install -Dm644 resources/app.metainfo.xml \
    "$pkgdir/usr/share/metainfo/com.github.bgub.CosmicExtAppletVigil.metainfo.xml"
  install -Dm644 resources/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.github.bgub.CosmicExtAppletVigil.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
