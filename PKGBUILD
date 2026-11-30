# Maintainer: Caleb Maclennan <caleb@alerque.com>

pkgname=osmo-live-git
_pkgname=${pkgname%-git}
pkgver=0.0.0.r5.g77f4901
pkgrel=1
pkgdesc='A simple Go tool to stream from your DJI Osmo straight to RTMP'
arch=(x86_64)
url="https://github.com/KevinCowleys/$_pkgname"
license=(MIT)
makedepends=(git
             go)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "$_pkgname"
	git tag v0.0.0 45046ee9 ||:
	git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd "$_pkgname"
	go mod download
}

build () {
	cd "$_pkgname"
	go build \
		-trimpath \
		-buildmode=pie \
		-mod=readonly \
		-modcacherw \
		-ldflags "-extldflags \"$LDFLAGS\" -X main.version=$pkgver" \
		.
}

package() {
	cd "$_pkgname"
	install -Dm0755 -t "$pkgdir/usr/bin/" $_pkgname
	install -Dm0644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
}
