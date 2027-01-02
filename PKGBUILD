# Maintainer: Boris Brock <gabrielborisbrock@gmail.com>
pkgname=rawpower
pkgver=0.9.0
pkgrel=1
pkgdesc='Fast RAW photo editor that develops photos on the graphics card'
arch=('x86_64')
url='https://github.com/BorisBrock/RawPower'
license=('AGPL-3.0-only' 'MIT' 'LGPL-2.1-only' 'BSD-3-Clause')
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon'
         'libxkbcommon-x11' 'openssl' 'vulkan-icd-loader' 'wayland' 'xdg-desktop-portal')
makedepends=('cargo' 'cmake' 'curl')
optdepends=('lensfun: database for the correction of lenses')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4a96e04c6c104c707bbe7089bcc946c018dc83665ff66b641aeb9caa78e367fd')

prepare() {
  cd "RawPower-$pkgver"
  tools/set-version.sh "$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "RawPower-$pkgver"
  # The build downloads ONNX Runtime to the cache.
  XDG_CACHE_HOME="$srcdir/cache" ./linux_build.sh
}

package() {
  cd "RawPower-$pkgver"
  # The app looks for the library in its own folder.
  install -Dm755 .build/linux/release/raw-power -t "$pkgdir/usr/lib/raw-power"
  install -Dm644 .build/linux/release/libonnxruntime.so.1 -t "$pkgdir/usr/lib/raw-power"
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/raw-power/raw-power "$pkgdir/usr/bin/raw-power"
  install -Dm644 assets/raw-power.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 assets/icon-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/raw-power.png"
  install -Dm644 LICENSE licenses/* -t "$pkgdir/usr/share/licenses/$pkgname"
}
