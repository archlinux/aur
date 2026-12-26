# Maintainer: Rafael Gumieri <rgumieri@gmail.com>
#
# AUR VCS package tracking main, versioned from git describe. Self-stamping:
# the commit and build time are read from the clone inside build(). There is
# no publisher step — the committed PKGBUILD is the published artifact, and
# the only placeholder is pkgver (overwritten by pkgver() at build time).
# Verification harness: packaging/aur/check.sh.

pkgname=nenya-git
pkgver=0.23.0
pkgrel=1
pkgdesc='Nenya is a lightweight, highly secure AI API Gateway/Proxy written in Go. Transparent middleware between AI coding clients and upstream LLM providers.'
arch=('x86_64' 'aarch64')
url='https://github.com/gumieri/nenya'
license=('Apache-2.0')
depends=('systemd')
makedepends=('go' 'git')
provides=('nenya')
conflicts=('nenya' 'nenya-bin')
options=('!strip')
source=('git+https://github.com/gumieri/nenya.git#branch=main')
sha256sums=('SKIP')

# Release-equivalent build flags: static binary, trimpath, no VCS stamping
# by go itself (version metadata is stamped explicitly below), and no
# toolchain auto-download — GOTOOLCHAIN=local fails loudly when the go.mod
# directive exceeds the installed toolchain instead of fetching one
# mid-build. Go caches are redirected inside the functions (makepkg sets
# $srcdir only for function execution, never at parse time) to keep all
# build state inside the build directory instead of the invoking user's home.
export CGO_ENABLED=0
export GOFLAGS='-trimpath -buildvcs=false'
export GOTOOLCHAIN=local

# check() runs by default on current makepkg, and a PKGBUILD can no longer
# opt out: '!check' was never a valid options= entry, and PKGBUILD-level
# BUILDENV overrides are rejected since pacman 7.0. Users who want to skip
# the suite pass makepkg --nocheck or set !check in their own makepkg.conf
# BUILDENV; packaging/aur/check.sh forces --check on verified trees.
pkgver() {
	cd "$srcdir/nenya"
	git describe --tags --long | sed 's/^v//;s/-/.r/;s/-/./g'
}

build() {
	local commit buildtime
	commit="$(git -C "$srcdir/nenya" rev-parse HEAD)"
	buildtime="$(git -C "$srcdir/nenya" log -1 --format=%cI)"
	export GOCACHE="$srcdir/gocache" GOPATH="$srcdir/gopath" GOMODCACHE="$srcdir/gomodcache"
	cd "$srcdir/nenya"
	go build -ldflags="-s -w -X github.com/nenya/internal/version.Version=$pkgver -X github.com/nenya/internal/version.Commit=$commit -X github.com/nenya/internal/version.BuildTime=$buildtime" -o nenya ./cmd/nenya
}

check() {
	export GOCACHE="$srcdir/gocache" GOPATH="$srcdir/gopath" GOMODCACHE="$srcdir/gomodcache"
	cd "$srcdir/nenya"
	go test ./... -timeout 5m
}

package() {
	cd "$srcdir/nenya"
	install -Dm755 nenya "$pkgdir/usr/bin/nenya"
	install -Dm644 deploy/nenya.service "$pkgdir/usr/lib/systemd/system/nenya.service"
	install -Dm644 deploy/nenya.socket "$pkgdir/usr/lib/systemd/system/nenya.socket"
	install -Dm644 examples/example.config.json "$pkgdir/etc/nenya/config.json.example"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
