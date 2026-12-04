# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=paper-age
pkgver=1.6.1
pkgrel=1
pkgdesc="Easy and secure paper backups of secrets via encrypted QR code"
arch=('x86_64')
url="https://github.com/matiaskorhonen/paper-age"
license=('MIT')
depends=()
makedepends=('cargo')
_tag="v$pkgver"
_srcdir="paper-age-$pkgver"
source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/matiaskorhonen/paper-age/tar.gz/refs/tags/$_tag")
sha256sums=('9436c35e817f41b20d0e8cb7ccc0308103c2196e777eda39eeacddac4e55026a')

prepare() {
	cd "$_srcdir"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "$_srcdir"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

package() {
	cd "$_srcdir"
	install -Dm755 "target/release/paper-age" "$pkgdir/usr/bin/paper-age"
	install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
	install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
	install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
