# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Frederik Schwan <freswa at archlinux dot org>

pkgname=slk
pkgver=0.70.1
pkgrel=1
pkgdesc='A blazingly fast Slack TUI'
arch=(x86_64 aarch64)
url='https://github.com/gammons/slk'
license=(MIT)
depends=(glibc)
makedepends=(git go xorg-server)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('cba3af821d83d57747f417ca79aded31aaa183b1c9cd4721df3953a60cdeb0ad')

prepare(){
    export GOPATH="${srcdir}"

    cd "$pkgname-$pkgver"
    go mod download -modcacherw
}

build() {
    export CGO_LDFLAGS="${LDFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

    cd "$pkgname-$pkgver"
    go build -tags 'goolm,sqlite_fts5' ./cmd/slk
}

check() {
    cd "$pkgname-$pkgver"
    go test -tags 'goolm,sqlite_fts5' ./...
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "$pkgname" -t "$pkgdir/usr/bin/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
