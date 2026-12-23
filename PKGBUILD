# Maintainer: Julien Virey <julien.virey+aur@gmail.com>

pkgname=gdg
pkgver=0.10.0
pkgrel=1
pkgdesc='Grafana Dash-n-Grab - CLI tool to backup and restore Grafana dashboards'
url='https://github.com/esnet/gdg'
arch=('aarch64' 'x86_64')
license=(BSD-3-Clause)
depends=('glibc')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('725614a32fffb5676c4992d45fb98eec5c278dfb23e6f1bcaa68b863b1968a8e')

prepare() {
  cd "$pkgname-$pkgver"
  export GOMODCACHE="${GOMODCACHE:-$srcdir/gomod}"
  go mod download -modcacherw
}

build() {
  local date
  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  date=$(date --rfc-3339=date)

  go build \
    -ldflags="-s -w -linkmode=external -X ${url#*//}/pkg/version.BuildDate=$date -X ${url#*//}/pkg/version.Version=$pkgver" \
    -o "$pkgname" "./cmd/$pkgname"
  go build \
    -ldflags="-s -w -linkmode=external -X ${url#*//}/pkg/version.BuildDate=$date -X ${url#*//}/pkg/version.Version=$pkgver" \
    -o "$pkgname-generate" "./cmd/$pkgname-generate"
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm755 "$pkgname-generate" "$pkgdir/usr/bin/$pkgname-generate"
  install -Dm644 config/gdg-example.yml "$pkgdir/usr/share/doc/$pkgname/gdg-example.yml"
  install -Dm644 config/templates-example.yml "$pkgdir/usr/share/doc/$pkgname/templates-example.yml"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  go clean -modcache
}
