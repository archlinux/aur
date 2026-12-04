# Maintainer: chris <c6ristian AT christian DOT moe>

pkgname=age-plugin-tag
pkgver=1.4.0
pkgrel=1
pkgdesc="A age plugin for P-256 tagged recipients."
arch=('aarch64' 'x86_64')
options=('!debug')
url="https://age-encryption.org"
license=('BSD-3-Clause')
depends=('glibc' 'age')
makedepends=('go')
source=(
	"https://github.com/FiloSottile/age/releases/download/v$pkgver/age-v$pkgver-source.tar.gz"
)

sha256sums=('402c8a0881b9fa797334e4d3243ea3435885f64ef313c57fcbba962b7625ff3e')

prepare() {
	cd "${srcdir}/age"
	mkdir build
	go mod download -modcacherw
}

build() {
	cd "${srcdir}/age"
	
	export GOPATH="$srcdir"/gopath
	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS}"
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

    go build -o build ./extra/age-plugin-tag/...
}

package() {
	cd "${srcdir}/age"
	
	install -Dm755 build/$pkgname "$pkgdir"/usr/bin/$pkgname
	install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
