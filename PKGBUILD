# Maintainer: Cypher-Monarch <monarchcypher@gmail.com>
# Upstream: https://github.com/elboletaire/manga-downloader

pkgname=manga-downloader-gui-bin
pkgver=28.0.0
pkgrel=2
pkgdesc="Desktop GUI for Manga Downloader"
arch=('x86_64' 'aarch64')
url="https://github.com/elboletaire/manga-downloader"
license=('AGPL-3.0-only')
depends=('gtk3' 'webkit2gtk-4.1')
provides=('manga-downloader-gui')
conflicts=('manga-downloader-gui')

source_x86_64=(
  "manga-downloader-gui.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-gui-v${pkgver}-linux-amd64.tar.gz"
)

source_aarch64=(
  "manga-downloader-gui.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-gui-v${pkgver}-linux-arm64.tar.gz"
)

sha256sums_x86_64=(
  'a59caf85bff8e3dc34bad46a06ee360b71f4749edd412afeff57d9d1c635509d'
)

sha256sums_aarch64=(
  '5ccc19af671ee9f6353176272176e4d408bb81813da4e310542550f94950f787'
)

package() {
  local appdir="$srcdir/manga-downloader-gui-v${pkgver}-linux-${CARCH/x86_64/amd64}"

  if [[ "$CARCH" == "aarch64" ]]; then
    appdir="$srcdir/manga-downloader-gui-v${pkgver}-linux-arm64"
  fi

  install -Dm755 "$appdir/manga-downloader-gui" \
    "$pkgdir/usr/bin/manga-downloader-gui"

  install -Dm644 "$appdir/manga-downloader-gui.desktop" \
    "$pkgdir/usr/share/applications/manga-downloader-gui.desktop"

  install -Dm644 "$appdir/manga-downloader-gui.png" \
    "$pkgdir/usr/share/pixmaps/manga-downloader-gui.png"

  install -Dm644 "$appdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
