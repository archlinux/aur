# Maintainer: Rafael Gumieri <rgumieri@gmail.com>
#
# AUR source package. Builds from the goreleaser-published source archive
# (a checksummed release asset covered by checksums.txt). The publisher
# (packaging/aur/publish.sh, exposed as `mise run aur:publish`) owns pkgver,
# sha256sums, _commit and _buildtime; the committed values are placeholders
# until the first publish. Verification harness: packaging/aur/check.sh.

pkgname=nenya
pkgver=0.23.1
pkgrel=1
pkgdesc='Nenya is a lightweight, highly secure AI API Gateway/Proxy written in Go. Transparent middleware between AI coding clients and upstream LLM providers.'
arch=('x86_64' 'aarch64')
url='https://github.com/gumieri/nenya'
license=('Apache-2.0')
depends=('systemd')
makedepends=('go')
conflicts=('nenya-bin' 'nenya-git')
options=('!strip')
source=("https://github.com/gumieri/nenya/releases/download/v$pkgver/nenya-$pkgver.tar.gz")
sha256sums=('cf3e1501016cbbae0b5ea14eed8f3203969e13245875b20d210868259ceed04d')

# Release-equivalent build flags: static binary, trimpath, no VCS stamping
# (the build tree is an extracted archive), and no toolchain auto-download —
# GOTOOLCHAIN=local fails loudly when the go.mod directive exceeds the
# installed toolchain instead of fetching one mid-build. Go caches are
# redirected inside the functions (makepkg sets $srcdir only for function
# execution, never at parse time) to keep all build state inside the build
# directory instead of the invoking user's home.
export CGO_ENABLED=0
export GOFLAGS='-trimpath -buildvcs=false'
export GOTOOLCHAIN=local

# Provenance stamped by the publisher from the release tag; placeholders keep
# the committed PKGBUILD lint-clean without pretending to know the values.
_commit='174d5f57d38c5a33670c17e9cedf64fdea68afe7'
_buildtime='2026-12-27T00:45:33Z'

build() {
	export GOCACHE="$srcdir/gocache" GOPATH="$srcdir/gopath" GOMODCACHE="$srcdir/gomodcache"
	cd "nenya-$pkgver"
	go build -ldflags="-s -w -X github.com/nenya/internal/version.Version=$pkgver -X github.com/nenya/internal/version.Commit=$_commit -X github.com/nenya/internal/version.BuildTime=$_buildtime" -o nenya ./cmd/nenya
}

check() {
	export GOCACHE="$srcdir/gocache" GOPATH="$srcdir/gopath" GOMODCACHE="$srcdir/gomodcache"
	cd "nenya-$pkgver"
	go test ./... -timeout 5m
}

package() {
	cd "nenya-$pkgver"
	install -Dm755 nenya "$pkgdir/usr/bin/nenya"
	install -Dm644 deploy/nenya.service "$pkgdir/usr/lib/systemd/system/nenya.service"
	install -Dm644 deploy/nenya.socket "$pkgdir/usr/lib/systemd/system/nenya.socket"
	install -Dm644 examples/example.config.json "$pkgdir/etc/nenya/config.json.example"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
