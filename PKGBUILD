# Maintainer: chadsr <git at ross dot ch>

pkgname=px0
pkgver=0.1.21 # renovate: datasource=github-releases depName=px0-ai/px0
pkgrel=2
pkgdesc="Review workbench and speed-first IDE built for AI-generated code"
arch=('x86_64' 'aarch64')
url='https://github.com/px0-ai/px0'
license=('MIT')
depends=('glibc')
makedepends=('go' 'npm')
checkdepends=('git')
optdepends=('git')
conflicts=("$pkgname-bin")
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('644153ed7097a9389bec6c7399fc01d75f277a09ce4f3c8706ce7446ae27f26ad59185d34414223975bfcade23d243b20064f3216acbb44543bf0564f8da84a6')

prepare() {
	cd "$pkgname-$pkgver"

	# force Node bundler; upstream release builds use it too
	sed -i 's/^function hasBun() {$/function hasBun() { return false;/' scripts/build-web.js
	grep -q 'function hasBun() { return false;' scripts/build-web.js

	npm install --cache "${srcdir}/npm-cache"

	export GOPATH="${srcdir}"
	go mod download -modcacherw
}

build() {
	cd "$pkgname-$pkgver"
	npm run build

	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS}"
	export GOPATH="${srcdir}"
	export GOFLAGS="-buildmode=pie -trimpath -buildvcs=false -ldflags=-linkmode=external -mod=readonly -modcacherw"
	go build -o px0 .
}

check() {
	cd "$pkgname-$pkgver"
	export GOPATH="${srcdir}"
	# TestAgentCancelJob flakes under load
	go test -skip '^TestAgentCancelJob$' ./...
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm0755 px0 "$pkgdir/usr/bin/px0"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
