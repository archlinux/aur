# Maintainer: Michal Skorupka <michal@skorupka.me>
pkgname=simplex-player
_name=simplex
pkgver=0.5.2
pkgrel=1
pkgdesc="Small desktop music player for Plex Media Server and compatible servers: albums first, gapless, light"
arch=('x86_64' 'aarch64')
url="https://github.com/crustovsky/simplex"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg' 'mpv' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja' 'pkgconf')
optdepends=('qt6-wayland: run as a Wayland window'
            'vulkan-icd-loader: draw with Vulkan (less memory than OpenGL)'
            'xdg-desktop-portal: the desktop file chooser for importing a headphone correction')
options=('!debug')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8e69dd406aa49fdf99effec6a9984b066df26a5922a7923eabbb0d3a5c9d2b73')

build() {
  cmake -S "$_name-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

check() {
  # No window and no sound: the tests talk to fake servers on localhost and
  # play generated files into mpv's null output.
  QT_QPA_PLATFORM=offscreen ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$_name-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
