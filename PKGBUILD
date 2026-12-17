# Maintainer: Amir Zarrinkafsh <nightah at me dot com>

# Built from master against the system's GTK3 and WebKitGTK. No updater key is linked in, so
# Divvy never checks for updates; pacman (an AUR helper) updates it.

pkgname=divvy-git
_pkgname=divvy
pkgver=0.3.3.r0.ga57e666
pkgrel=1
pkgdesc='Path of Exile 2 price-check overlay (development version)'
arch=('x86_64' 'aarch64')
url='https://github.com/BorrowedMirror/divvy'
license=('Apache-2.0')
depends=('cairo' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk-layer-shell' 'gtk3' 'libsoup3' 'libx11'
  'libxkbcommon' 'wayland' 'webkit2gtk-4.1')
makedepends=('git' 'go' 'nodejs' 'pnpm')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git"
  'divvy.desktop')
sha256sums=('SKIP'
  'e977685a3f2ddf9e73558cbf09873f4f1478afbbd4276ce8dcc9b37663e080c3')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$_pkgname"
  pnpm --dir web install --frozen-lockfile --store-dir "$srcdir/pnpm-store"
  pnpm --dir web build
  # Divvy's Vulkan layer, which the binary embeds and installs: Wayland-native hotkeys need it.
  bash layer/build.sh

  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  # The version Divvy reports, as SemVer: 0.1.0-r1.gffaad57.
  local version
  version="$(git describe --long --tags --abbrev=7 | sed 's/^v//;s/-\([0-9]*\)-g/-r\1.g/')"
  go build -tags gtk3,production \
    -ldflags "-linkmode=external -X github.com/BorrowedMirror/divvy/internal/app.Version=$version" \
    -o divvy ./cmd/divvy
}

package() {
  cd "$_pkgname"
  install -Dm755 divvy "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 build/appicon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_pkgname.png"
  install -Dm644 "$srcdir/divvy.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
}
