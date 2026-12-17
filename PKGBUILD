# Maintainer: Amir Zarrinkafsh <nightah at me dot com>

# The release tag, built against the system's GTK3 and WebKitGTK. .github/workflows/aur.yml
# publishes this file to the AUR when a release is published, with pkgver and sha256sums set from
# the release. No updater key is linked in, so Divvy never checks for updates; pacman updates it.

pkgname=divvy
pkgver=0.3.4
pkgrel=1
pkgdesc='Path of Exile 2 price-check overlay'
arch=('x86_64' 'aarch64')
url='https://github.com/BorrowedMirror/divvy'
license=('Apache-2.0')
depends=('cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk-layer-shell' 'gtk3' 'libsoup3' 'libx11'
  'libxkbcommon' 'wayland' 'webkit2gtk-4.1')
makedepends=('go' 'nodejs' 'pnpm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
  'divvy.desktop')
sha256sums=('96bec792edf64e71bae7b39ff07888e759653010ebc89e2959cce1476198070d'
  'e977685a3f2ddf9e73558cbf09873f4f1478afbbd4276ce8dcc9b37663e080c3')

build() {
  cd "$pkgname-$pkgver"
  pnpm --dir web install --frozen-lockfile --store-dir "$srcdir/pnpm-store"
  pnpm --dir web build
  # Divvy's Vulkan layer, which the binary embeds and installs: Wayland-native hotkeys need it.
  bash layer/build.sh

  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  go build -tags gtk3,production \
    -ldflags "-linkmode=external -X github.com/BorrowedMirror/divvy/internal/app.Version=$pkgver" \
    -o divvy ./cmd/divvy
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 divvy "$pkgdir/usr/bin/$pkgname"
  install -Dm644 build/appicon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$pkgname.png"
  install -Dm644 "$srcdir/divvy.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
}
