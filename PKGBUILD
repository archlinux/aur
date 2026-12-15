# Maintainer: ldgnu <ldgnu@users.noreply.github.com>
# minitone — TUI music player (YouTube / Radio / Navidrome / local / Apple Music)

pkgname=minitone
pkgver=0.5.0
pkgrel=1
pkgdesc="TUI music player for YouTube, radio, Navidrome, local files and Apple Music"
arch=('x86_64' 'aarch64')
url="https://github.com/ldgnu/minitone"
license=('MIT')
depends=('mpv')
optdepends=(
  'yt-dlp: YouTube search and stream resolve'
  'ffmpeg: extra format support for mpv'
  'chromium: Apple Music playback (hidden Chromium driven over CDP)'
  'google-chrome: Apple Music playback, alternative to chromium'
)
makedepends=('go')
provides=("${pkgname}")
conflicts=("${pkgname}-bin")
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
# The v${pkgver} tag does not exist yet, so the tarball cannot be hashed.
# Once the tag is pushed, replace SKIP with the real sum:
#   updpkgsums
#   # or, without downloading: curl -sL <source URL> | sha256sum
sha256sums=('b8531588063ca149d4a0717333d951f453b5ae02da89e9b5373cfeae56b9356b')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export CGO_ENABLED=0
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build -ldflags="-s -w -X github.com/ldgnu/minitone/internal/app.Version=${pkgver}" \
    -o minitone ./cmd/minitone/
}

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  go test -short ./...
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 minitone "${pkgdir}/usr/bin/minitone"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  if [[ -f LICENSE ]]; then
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}
