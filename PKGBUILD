# Maintainer: Cypher-Monarch <monarchcypher@gmail.com>
# Upstream: https://github.com/elboletaire/manga-downloader

pkgname=manga-downloader-bin
pkgver=28.0.0
pkgrel=1
pkgdesc="CLI tool to download manga and comics from 595+ websites"
arch=('x86_64' 'aarch64' 'i686')
url="https://github.com/elboletaire/manga-downloader"
license=('AGPL-3.0-only')
provides=('manga-downloader')
conflicts=('manga-downloader')

source=('LICENSE::https://raw.githubusercontent.com/elboletaire/manga-downloader/v'"$pkgver"'/LICENSE')

source_x86_64=(
  "manga-downloader.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-amd64.tar.gz"
  "manga-downloader.tar.gz.md5::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-amd64.tar.gz.md5"
)

source_aarch64=(
  "manga-downloader.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-arm64.tar.gz"
  "manga-downloader.tar.gz.md5::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-arm64.tar.gz.md5"
)

source_i686=(
  "manga-downloader.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-386.tar.gz"
  "manga-downloader.tar.gz.md5::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-386.tar.gz.md5"
)

md5sums=('SKIP')
md5sums_x86_64=('SKIP' 'SKIP')
md5sums_aarch64=('SKIP' 'SKIP')
md5sums_i686=('SKIP' 'SKIP')

prepare() {
  local published_checksum archive_checksum

  published_checksum=$(tr -d '[:space:]' <"$srcdir/manga-downloader.tar.gz.md5")

  [[ "$published_checksum" =~ ^[[:xdigit:]]{32}$ ]] || {
    error "Invalid upstream MD5 checksum"
    return 1
  }

  archive_checksum=$(md5sum "$srcdir/manga-downloader.tar.gz" | cut -d ' ' -f1)

  [[ "${archive_checksum,,}" == "${published_checksum,,}" ]] || {
    error "MD5 checksum mismatch"
    return 1
  }
}

package() {
  local binary

  binary=$(find "$srcdir" -type f -name manga-downloader -print -quit)

  [[ -n "$binary" ]] || {
    error "manga-downloader binary not found"
    return 1
  }

  install -Dm755 "$binary" "$pkgdir/usr/bin/manga-downloader"
  install -Dm644 "$srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
