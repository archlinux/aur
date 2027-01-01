# Maintainer: Reki <reki@nekolayer.net>
pkgname=transgui-fyne
pkgver=0.2.8
pkgrel=1
pkgdesc="Go + Fyne rewrite of Transmission Remote GUI"
arch=('x86_64' 'aarch64')
url="https://github.com/rioky/transgui-fyne"
license=('GPL-2.0-or-later')
depends=('glibc' 'gcc-libs' 'mesa' 'wayland' 'libx11' 'libxcursor' 'libxrandr'
         'libxinerama' 'libxi' 'libxkbcommon' 'libxxf86vm' 'dbus'
         'hicolor-icon-theme')
makedepends=('go' 'gcc' 'pkgconf' 'wayland' 'libxxf86vm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e2cc0ff8b317e53c9d604cf1288bdc1dcdf6edeac752096e88bf50cd77625bb0')

# Build from source (CGO/GLFW). The upstream go.mod uses a
# replace directive pointing at the module root, so build in place.
prepare() {
  cd "$srcdir/$pkgname-$pkgver"
  # go.mod has `replace transgui-fyne => ..`; it is a no-op for the
  # main module, but remove it so builds do not depend on the parent.
  sed -i '/^replace transgui-fyne => /d' go.mod
}

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export CGO_ENABLED=1
  go build -trimpath -ldflags "-s -w" -o transgui-fyne .
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm755 transgui-fyne "$pkgdir/usr/bin/transgui-fyne"
  install -Dm644 packaging/linux/transgui-fyne.desktop \
    "$pkgdir/usr/share/applications/transgui-fyne.desktop"
  install -Dm644 icon.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/transgui-fyne.png"
  install -Dm644 README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
