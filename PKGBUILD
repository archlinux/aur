# Maintainer: bnema <b at bnema dot dev>
# The release workflow sets pkgver and publishes this file to the AUR on every
# release tag, so the AUR version never falls behind the latest tag.
pkgname=vev-git
pkgver=0.12.0.r0.g5c69255
pkgrel=1
pkgdesc='Terminal multiplexer with a per-user daemon, server-side rendering, and minimal socket/SSH diffs (git version)'
arch=('x86_64' 'aarch64')
url='https://git.bnema.dev/vev'
license=('MIT')
makedepends=('go>=2:1.27' 'git')
provides=('vev')
conflicts=('vev' 'vev-bin')
source=('git+https://git.bnema.dev/vev.git')
sha256sums=('SKIP')

pkgver() {
	cd vev
	# v0.12.0-5-gabc1234 -> 0.12.0.r5.gabc1234. Pre-release tags (v0.13.0-rc.1)
	# are skipped: pacman sorts 0.13.0.rc.1 after 0.13.0.
	git describe --long --tags --abbrev=7 --exclude='*-*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
	cd vev
	export GOPATH="$srcdir/gopath" GOFLAGS='-mod=readonly -modcacherw' GOTOOLCHAIN=local
	go mod download
}

build() {
	cd vev
	export GOPATH="$srcdir/gopath" CGO_ENABLED=0 GOTOOLCHAIN=local GOPROXY=off
	export GOFLAGS='-mod=readonly -modcacherw -trimpath -buildvcs=false -buildmode=pie'
	local pkg=bnema.dev/vev/internal/app
	local commit date
	commit=$(git rev-parse --short HEAD)
	date=$(date -u -d "@${SOURCE_DATE_EPOCH:-$(git log -1 --format=%ct)}" +%Y-%m-%dT%H:%M:%SZ)
	go build -ldflags "-X $pkg.version=$pkgver -X $pkg.commit=$commit -X $pkg.date=$date" -o vev .
}

check() {
	cd vev
	./vev --version
}

package() {
	cd vev
	install -Dm755 vev "$pkgdir/usr/bin/vev"
	install -Dm755 scripts/vev-bar-top-right "$pkgdir/usr/bin/vev-bar-top-right"
	install -Dm755 scripts/vev-bar-bottom-right "$pkgdir/usr/bin/vev-bar-bottom-right"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
