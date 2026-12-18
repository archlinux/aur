# Maintainer: krishnassh <krishna.pytech@gmail.com>
#
# pkgver and sha256sums are rewritten by the release workflow; .SRCINFO is
# generated at publish time, so it is not kept in this repository.
pkgname=gophertube
pkgver=3.0.1
pkgrel=1
pkgdesc="Minimal terminal YouTube client"
arch=('x86_64' 'aarch64' 'i686' 'armv7h')
url="https://github.com/KrishnaSSH/GopherTube"
license=('GPL-3.0-only')
depends=('fzf' 'chafa' 'mpv' 'yt-dlp')
optdepends=('ffmpeg: merge video and audio when downloading')
makedepends=('go')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('29f5a551a0bc30050f04f68a927badc0e081cd2b65e0b3a42809bfdc1b63bf5f')

prepare() {
  cd "$pkgname-$pkgver"
  # Fetch modules here, where network access is expected, not in build().
  GOFLAGS='-modcacherw' go mod download
}

build() {
  cd "$pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOFLAGS='-trimpath -mod=readonly -modcacherw'
  go build \
    -ldflags "-s -w -X github.com/krishnassh/gophertube/internal/cli.VERSION=$pkgver" \
    -o "$pkgname" .
}

check() {
  cd "$pkgname-$pkgver"
  go test ./...
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 man/gophertube.1 "$pkgdir/usr/share/man/man1/gophertube.1"
  install -Dm644 config/gophertube.toml "$pkgdir/usr/share/doc/$pkgname/gophertube.toml.example"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
