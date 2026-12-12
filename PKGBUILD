# Maintainer: Cypher-Monarch <monarchcypher@gmail.com>
# Upstream: https://github.com/elboletaire/manga-downloader

pkgname=manga-downloader-bin
pkgver=28.2.0
pkgrel=1
pkgdesc="CLI tool to download manga and comics from 595+ websites"
arch=('x86_64' 'aarch64' 'i686')
url="https://github.com/elboletaire/manga-downloader"
license=('AGPL-3.0-only')
provides=('manga-downloader')
conflicts=('manga-downloader')

_manifest="manga-downloader-v${pkgver}-SHA256SUMS.txt"

source=(
  "LICENSE::https://raw.githubusercontent.com/elboletaire/manga-downloader/v${pkgver}/LICENSE"
  "${_manifest}::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/${_manifest}"
)

source_x86_64=(
  "manga-downloader-v${pkgver}-linux-amd64.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-amd64.tar.gz"
)

source_aarch64=(
  "manga-downloader-v${pkgver}-linux-arm64.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-arm64.tar.gz"
)

source_i686=(
  "manga-downloader-v${pkgver}-linux-386.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-v${pkgver}-linux-386.tar.gz"
)

# The manifest is pinned; individual archive hashes are verified in prepare().
sha256sums=(
  'SKIP'
  '00c00033327b70220354d4ef407943a30a1fcbbe8bcaf8ffc954ae73904a5822'
)

sha256sums_x86_64=('SKIP')
sha256sums_aarch64=('SKIP')
sha256sums_i686=('SKIP')

prepare() {
  local archive expected actual

  case "$CARCH" in
  x86_64)
    archive="manga-downloader-v${pkgver}-linux-amd64.tar.gz"
    ;;
  aarch64)
    archive="manga-downloader-v${pkgver}-linux-arm64.tar.gz"
    ;;
  i686)
    archive="manga-downloader-v${pkgver}-linux-386.tar.gz"
    ;;
  esac

  expected=$(
    awk -v file="$archive" '
      $2 == file { print $1; found=1 }
      END { if (!found) exit 1 }
    ' "$srcdir/$_manifest"
  ) || {
    error "Archive checksum not found in upstream manifest"
    return 1
  }

  [[ "$expected" =~ ^[[:xdigit:]]{64}$ ]] || {
    error "Invalid SHA-256 checksum in upstream manifest"
    return 1
  }

  actual=$(sha256sum "$srcdir/$archive")
  actual=${actual%% *}

  [[ "${actual,,}" == "${expected,,}" ]] || {
    error "SHA-256 checksum mismatch for $archive"
    return 1
  }

  msg "SHA-256 checksum verified for $archive"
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
