# Maintainer: Luis Martinez <aur at lmartinez dot dev>

pkgname=azion-cli
pkgver=4.30.0
pkgrel=1
pkgdesc="Efficient creation and management of applications on Azion Edge Platform"
arch=(x86_64 aarch64 i686 armv7h)
url="https://github.com/aziontech/azion"
license=(MIT)
depends=(glibc)
makedepends=(go)
source=("$pkgname-$pkgver.tar.gz::$url/archive/$pkgver.tar.gz")
sha256sums=('999ad2f7f938be516439dc68c998ff74e8886df243207051e0f327edd62e2323')

prepare() {
    export GOPATH="$srcdir"
    cd "azion-$pkgver"
    go mod download -modcacherw
}

build() {
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

    cd "azion-$pkgver"
    make build
}

check() {
    cd "azion-$pkgver"
    go test ./...
}

package() {
    cd "azion-$pkgver"
    install -Dm755 bin/azion -t "$pkgdir/usr/bin/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md SUPPORT.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
