# Maintainer: Veer Pratap Singh <veerpratapsinghkkr@outlook.com>
# Maintainer: Archit Arora <arora.archit19@gmail.com>

pkgname=whats4linux
pkgver=0.1.0
pkgrel=1
_commit=b6ea06bf7d515736537941e98122b6b7e60f1b78
pkgdesc='Desktop messaging and calling client built with GTK 4'
arch=('x86_64')
url='https://github.com/lugvitc/whats4linux'
license=('AGPL-3.0-or-later')
depends=('gtk4>=1:4.22' 'libjpeg-turbo' 'libayatana-appindicator' 'ffmpeg'
         'hicolor-icon-theme' 'gst-plugin-gtk4' 'gst-plugins-base' 'gst-plugins-good'
         'gst-plugins-bad' 'gst-libav')
makedepends=('go>=2:1.26.5' 'pkgconf' 'gobject-introspection')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e6aa0dc4abfc9ac0b07513fec79bac8181b611ac66b5716fcdfcafca97cd3340')

prepare() {
  cd "$pkgname-$pkgver"
  export GOTOOLCHAIN=local
  go mod vendor
  (cd systray && go mod vendor)
}

build() {
  cd "$pkgname-$pkgver"
  # The generated GTK bindings can exhaust a small /tmp.
  export TMPDIR="$srcdir" GOTMPDIR="$srcdir"
  export CGO_CPPFLAGS="$CPPFLAGS" CGO_CFLAGS="$CFLAGS" CGO_LDFLAGS="$LDFLAGS"
  BUILD_VERSION="$pkgver" BUILD_TYPE=arch GITHUB_SHA="$_commit" \
    bash scripts/build-linux-native.sh arch
}

package() {
  cd "$pkgname-$pkgver"
  local share=packaging/AppImage/AppDir/usr/share
  local appid=net.lugvitc.whats4linux

  install -Dm755 -t "$pkgdir/usr/bin" build/bin/whats4linux build/bin/whats4linux_tray
  install -Dm644 "$share/applications/$appid.desktop" "$pkgdir/usr/share/applications/$appid.desktop"
  install -Dm644 "$share/hicolor/512x512/apps/$appid.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/$appid.png"
}
