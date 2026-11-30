# Maintainer: Caleb Maclennan <caleb@alerque.com>

pkgname=osmo-live-git
_pkgname=${pkgname%-git}
pkgver=0.0.0.r5.g77f4901
pkgrel=2
pkgdesc='A simple Go tool to stream from your DJI Osmo straight to RTMP (patched for Pocket 3)'
arch=(x86_64)
url="https://github.com/KevinCowleys/$_pkgname"
license=(MIT)
makedepends=(git
             go)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("git+$url.git"
        0001-arm-pairing-fff5-git-am.patch
        0002-dont-regress-pairing-state.patch
        0003-send-rtmp-start.patch)
sha256sums=('SKIP'
            'a18c30f2604b756f1a16064053c1dc0f29fae141567d8a19333d261067b7c15d'
            'f8614f693792ebd8e24f4a05c4575fed4c74367b766e3e9563563d2c051d2b9d'
            '6bdd9faec81fac75d9e4b596f3d63d1c66f00d44116d8e74ea73aac3fa9be205')

prepare() {
	cd "$_pkgname"
	git am ../0001-arm-pairing-fff5-git-am.patch
	git am ../0002-dont-regress-pairing-state.patch
	git am ../0003-send-rtmp-start.patch
	go mod download
}

pkgver() {
	cd "$_pkgname"
	git tag v0.0.0 45046ee9 ||:
	git describe --long --tags HEAD~3 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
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
