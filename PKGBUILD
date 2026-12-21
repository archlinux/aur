# Maintainer: smiley <smiley@archlinux.org>

pkgname=cosmic-ext-mail
pkgver=0.3.0
pkgrel=1
pkgdesc='Mail client for the COSMIC desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/cosmic-ext-orbit/cosmic-ext-mail'
license=('GPL-3.0-only')
options=('!lto')
depends=(
  'ca-certificates'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxkbcommon'
  'openssl'
  'zlib'
)
makedepends=(
  'cargo'
  'clang'
  'git'
  'just'
  'pkgconf'
)
conflicts=('cosmic-ext-mail-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('efea288d876c2549a4b6a83d30b31dad6859cdb6587597650edcde4900e42307')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  just build-release --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/cosmic-ext-mail "$pkgdir/usr/bin/cosmic-ext-mail"
  install -Dm644 target/xdgen/app.desktop "$pkgdir/usr/share/applications/dev.edfloreshz.Mail.desktop"
  install -Dm644 target/xdgen/app.metainfo.xml "$pkgdir/usr/share/appdata/dev.edfloreshz.Mail.metainfo.xml"
  install -Dm644 resources/icons/hicolor/scalable/apps/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.edfloreshz.Mail.svg"
  install -Dm644 resources/icons/hicolor/symbolic/apps/dev.edfloreshz.Mail-symbolic.svg \
    "$pkgdir/usr/share/icons/hicolor/symbolic/apps/dev.edfloreshz.Mail-symbolic.svg"
  install -Dm644 resources/icons/hicolor/symbolic/apps/dev.edfloreshz.Mail-unread-symbolic.svg \
    "$pkgdir/usr/share/icons/hicolor/symbolic/apps/dev.edfloreshz.Mail-unread-symbolic.svg"
  install -d "$pkgdir/usr/share/dbus-1/services"
  sed 's|@bin@|/usr/bin/cosmic-ext-mail|' resources/app.service \
    > "$pkgdir/usr/share/dbus-1/services/dev.edfloreshz.Mail.service"
}
