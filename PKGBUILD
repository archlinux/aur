# Maintainer: Dux Labs <DuxLabsDev at gmail dot com>

pkgname=dux-icons
pkgver=2.2.0
pkgrel=1
pkgdesc='Icon theme generator that follows your Material colors'
arch=(x86_64 aarch64)
url="https://github.com/duxlabs-dev/$pkgname"
license=(MIT Apache-2.0)
depends=(hicolor-icon-theme)
makedepends=(go)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('fb77accfd3d07822f0d35f239a29862c79f4ec355995080169ffde9d2771648e')

prepare() {
  mkdir -p gomodcache
}

build() {
  cd "$pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  export GOMODCACHE="$srcdir/gomodcache"
  export GOTOOLCHAIN=local
  go build -o bin/$pkgname ./cmd/$pkgname
}

check() {
  cd "$pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  export GOMODCACHE="$srcdir/gomodcache"
  export GOTOOLCHAIN=local
  make test
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 bin/$pkgname "$pkgdir/usr/bin/$pkgname"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}
