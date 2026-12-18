# Maintainer: Michal Skorupka <michal@skorupka.me>
pkgname=superfar
pkgver=1.0.0
pkgrel=1
pkgdesc="Dual-pane file manager: Directory Opus workflow, Thunar weight, FAR-style function keys"
arch=('x86_64' 'aarch64')
url="https://github.com/crustovsky/superfar"
license=('MIT')
depends=('qt6-base' 'glib2' 'glycin' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja' 'pkgconf')
optdepends=('gvfs: trash, mounts, network shares, administrator access'
            'libarchive: open archives as folders, pack into them'
            '7zip: open encrypted 7z and rar archives'
            'tumbler: thumbnails and media previews'
            'poppler: PDF pages in the preview'
            'ffmpeg: video and audio in the preview, with sound'
            'bat: syntax colours in the viewer and the preview'
            'xdg-terminal-exec: F4 and the command line in your terminal')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('82a99fc2b565a6e1e305dc9bcff6383189c15d160502f495d31121c9fd9f9a81')

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

check() {
  # Names are UTF-8; C.UTF-8 is there on every system, generated or not.
  LANG=C.UTF-8 LC_ALL=C.UTF-8 ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
