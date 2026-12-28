# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reminal
pkgver=3.22.117
pkgrel=1
pkgdesc="Access the windows, desktops and terminals of your machines from any browser"
arch=(x86_64 aarch64)
url="https://github.com/harshalgajjar/Reminal"
license=(AGPL-3.0-only)
depends=(glibc)
makedepends=(go)
options=(!debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('c0faa11e11868586930aaa3c524fb0d00a85c9a5b160bdf5a04eb147a07d4087')

_pkgname="${pkgname^}"

prepare() {
    export GOPATH="$srcdir"
    cd "$_pkgname-$pkgver"
    go mod download -modcacherw
    sed -i '/CGO_ENABLED/s/0/1/' scripts/build.sh
}

build() {
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
    cd "$_pkgname-$pkgver"
    VERSION="$pkgver" make build
}

check() {
    cd "$_pkgname-$pkgver"
    go test ./... -skip "TestHidesInputOnlyWhileEchoIsOff"
}

package() {
    cd "$_pkgname-$pkgver"
    install -Dm755 dist/reminal -t "$pkgdir/usr/bin/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
