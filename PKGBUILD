# Maintainer: Cypher-Monarch <monarchcypher@gmail.com>
# Upstream: https://github.com/elboletaire/manga-downloader

pkgname=manga-downloader-gui-bin
pkgver=28.0.0
pkgrel=1
pkgdesc="Desktop GUI for Manga Downloader"
arch=('x86_64' 'aarch64')
url="https://github.com/elboletaire/manga-downloader"
license=('AGPL-3.0-only')
depends=('gtk3' 'webkit2gtk-4.1')
provides=('manga-downloader-gui')
conflicts=('manga-downloader-gui')

source=('LICENSE::https://raw.githubusercontent.com/elboletaire/manga-downloader/v'"$pkgver"'/LICENSE')

source_x86_64=(
  "manga-downloader-gui.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-gui-v${pkgver}-linux-amd64.tar.gz"
)

source_aarch64=(
  "manga-downloader-gui.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-gui-v${pkgver}-linux-arm64.tar.gz"
)

sha256sums=('SKIP')
sha256sums_x86_64=(
  'a59caf85bff8e3dc34bad46a06ee360b71f4749edd412afeff57d9d1c635509d'
)
sha256sums_aarch64=(
  '5ccc19af671ee9f6353176272176e4d408bb81813da4e310542550f94950f787'
)

package() {
  local binary

  binary=$(find "$srcdir" -type f \
    -name manga-downloader-gui -print -quit)

  [[ -n "$binary" ]] || {
    error "GUI executable not found"
    return 1
  }

  install -Dm755 "$binary" \
    "$pkgdir/usr/bin/manga-downloader-gui"

  install -Dm644 "$srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -Dm644 /dev/stdin \
    "$pkgdir/usr/share/applications/manga-downloader.desktop" <<'EOF'
[Desktop Entry]
Name=Manga Downloader
Comment=Download manga and comics
Exec=manga-downloader-gui
Terminal=false
Type=Application
Categories=Network;Utility;
Icon=applications-internet
EOF
}
