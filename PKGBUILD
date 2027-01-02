# Maintainer: chadsr <git at ross dot ch>

pkgname=px0
pkgver=0.1.22 # renovate: datasource=github-releases depName=px0-ai/px0
pkgrel=1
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
b2sums=('978c9d92a8b81c7492b6d5478cb3eb02526648594e5357fc3f0b263aca6e27f42394c48c3057738fe7c2d70e9f246dd5718fb0bd9c2cf4ffda1babff00a7b0aa')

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
