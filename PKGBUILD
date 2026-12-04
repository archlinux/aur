# Maintainer: zhiwei_zhurj <zhiwei.zhurj@gmail.com>
# Release template. The published AUR package uses a GitHub Release tarball
# that contains vendor/ so the build works offline in a clean chroot.
pkgname=amzwv
pkgver=1.0.0
pkgrel=1
pkgdesc='Terminal calculator for Amazon freight, tax, labeling and discount costs'
arch=('x86_64' 'aarch64')
url='https://github.com/artillerymans/AmzWv'
license=('MIT')
depends=()
makedepends=('go')
options=('!strip' '!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/artillerymans/AmzWv/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
# Checksums pinned to the v1.0.0 release asset.
sha256sums=('485659d3bd39bc03fd5491fe4a4b22872c4e800d1673df82f08f1126ab9aecbf')

build() {
  cd "$pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOFLAGS='-mod=vendor'
  go build -trimpath -buildvcs=false \
    -ldflags "-s -w -X github.com/artillerymans/amzwv/internal/version.Version=$pkgver" \
    -o amzwv ./cmd/amzwv
}

check() {
  cd "$pkgname-$pkgver"
  GOFLAGS='-mod=vendor' go test ./...
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 amzwv "$pkgdir/usr/bin/amzwv"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 docs/amzwv.1 "$pkgdir/usr/share/man/man1/amzwv.1"
}
