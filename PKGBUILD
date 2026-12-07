# Maintainer: smiley <smiley@archlinux.org>

pkgname=cosmic-ext-calendar
pkgver=0.2.1
pkgrel=2
pkgdesc='Calendar application for the COSMIC desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/cosmic-ext-orbit/cosmic-ext-calendar'
license=('GPL-3.0-only')
options=('!lto')
depends=(
  'ca-certificates'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxkbcommon'
  'openssl'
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
conflicts=('cosmic-ext-calendar-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('60544e6c38e3b9011b23616a111b273db9e8c3cee1f2327dd947f6dfc7d73a64')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"

  # Upstream ships no MimeType, so COSMIC Settings / XDG cannot discover the
  # app for the `text/calendar` handler and shows it as "Not installed".
  # Drop this patch once fixed upstream (issue / PR):
  # https://github.com/cosmic-ext-orbit/cosmic-ext-calendar/issues/29
  # https://github.com/cosmic-ext-orbit/cosmic-ext-calendar/pull/30
  sed -i '/^MimeType=/d' resources/app.desktop
  printf 'MimeType=text/calendar;\n' >> resources/app.desktop
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  just build-release --frozen
}

check() {
  cd "$pkgname-$pkgver"
  appstreamcli validate --no-net resources/app.metainfo.xml
  desktop-file-validate resources/app.desktop resources/notifications.desktop
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/cosmic-ext-calendar "$pkgdir/usr/bin/cosmic-ext-calendar"
  install -Dm644 resources/app.desktop "$pkgdir/usr/share/applications/dev.edfloreshz.Calendar.desktop"
  install -Dm644 resources/notifications.desktop "$pkgdir/etc/xdg/autostart/dev.edfloreshz.Calendar.Notifications.desktop"
  install -Dm644 resources/app.metainfo.xml "$pkgdir/usr/share/appdata/dev.edfloreshz.Calendar.metainfo.xml"
  install -Dm644 resources/icons/hicolor/scalable/apps/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.edfloreshz.Calendar.svg"
}
