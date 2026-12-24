# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=whyd
pkgver=0.3.0
pkgrel=1
pkgdesc="Diagnose why your Linux system froze, crashed or shut down"
arch=('x86_64')
url="https://github.com/vmaltarello/whyd"
license=('GPL-3.0-or-later')
depends=('glibc')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://github.com/vmaltarello/whyd/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f49b1045e2bb506e94751b3ebcbaf236618d4c64ac4ba495953e1c1d727372b4')

build() {
	cd "$pkgname-$pkgver"
	go build -trimpath -buildmode=pie -ldflags "-buildid= -X main.version=$pkgver" -o build/whyd ./cmd/whyd
}

check() {
	cd "$pkgname-$pkgver"
	# Upstream's UI tests assume the recorded sessions (Oct 2026) are less than
	# 30 days old; they fail once the fixtures age past that window.
	go test ./internal/... -skip '^(TestArrowsOnly|TestSessionLoading|TestOnlyBadWhileLoading|TestKernelChanged)$'
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm755 build/whyd "$pkgdir/usr/bin/whyd"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
