# Maintainer: Daniel Azevedo <daniazevedo77@posteo.net>

pkgname=qsd77
pkgver=1.5.0
pkgrel=1
pkgdesc="CLI bridge for Utumno"
arch=('x86_64' 'aarch64')
url="https://github.com/dani-77/qsd77"
license=('MIT')
depends=('glibc' 'quickshell')
makedepends=('go')
optdepends=(
  'utumno: the default shell qsd77 talks to'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('94e0bbf3e1841085b99a7f4a4f4c6071ff10d1d5643e82f433d3893e6420e153')

prepare() {
    cd "$pkgname-$pkgver"
    # Unlike the Void template (go get cobra@latest), build against the
    # versions pinned in go.sum.
    go mod download
}

build() {
    cd "$pkgname-$pkgver"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
    go build -o qsd77 .
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 qsd77 "$pkgdir/usr/bin/qsd77"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
