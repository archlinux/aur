# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=sasqwatch
pkgver=0.3.1
pkgrel=1
pkgdesc="A modern take on the classic watch command"
arch=('x86_64')
url="https://github.com/fabio42/sasqwatch"
license=('MIT')
depends=()
makedepends=('go>=1.25.0')
_tag="v${pkgver}"
_srcdir="sasqwatch-${pkgver}"
source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/fabio42/sasqwatch/tar.gz/refs/tags/$_tag")
sha256sums=('d2e865598a92c7d7fdbfc0db5de3f9bc7353043c7716b2293bea030207daca61')
function build() {
	cd "$_srcdir"
	export CGO_ENABLED=0
	export GOFLAGS="-trimpath -mod=readonly -modcacherw"
	go build -o "$pkgname" .
}
function package() {
	cd "$_srcdir"
	install -Dm755 "sasqwatch" "$pkgdir/usr/bin/$pkgname"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
