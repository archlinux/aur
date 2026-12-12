# Maintainer: Cypher-Monarch <monarchcypher@gmail.com>
# Upstream: https://github.com/elboletaire/manga-downloader

pkgname=manga-downloader-gui-bin
pkgver=28.2.0
pkgrel=1
pkgdesc="Desktop GUI for Manga Downloader"
arch=('x86_64' 'aarch64')
url="https://github.com/elboletaire/manga-downloader"
license=('AGPL-3.0-only')
depends=('gtk3' 'webkit2gtk-4.1')
provides=('manga-downloader-gui')
conflicts=('manga-downloader-gui')

_manifest="manga-downloader-gui-v${pkgver}-SHA256SUMS.txt"

source=(
  "${_manifest}::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/${_manifest}"
)

source_x86_64=(
  "manga-downloader-gui-v${pkgver}-linux-amd64.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-gui-v${pkgver}-linux-amd64.tar.gz"
)

source_aarch64=(
  "manga-downloader-gui-v${pkgver}-linux-arm64.tar.gz::https://github.com/elboletaire/manga-downloader/releases/download/v${pkgver}/manga-downloader-gui-v${pkgver}-linux-arm64.tar.gz"
)

# The manifest is pinned; individual archive hashes are verified in prepare().
sha256sums=(
  'c0408b0ec16211c756a0040ca6cbddc7b719852aa1978e27c13d9ccab50b12ca'
)

sha256sums_x86_64=('SKIP')
sha256sums_aarch64=('SKIP')

prepare() {
  local archive expected actual

  case "$CARCH" in
  x86_64)
    archive="manga-downloader-gui-v${pkgver}-linux-amd64.tar.gz"
    ;;
  aarch64)
    archive="manga-downloader-gui-v${pkgver}-linux-arm64.tar.gz"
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
