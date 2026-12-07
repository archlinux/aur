# Maintainer: Ivan Shapovalov <intelfx@intelfx.name>
# Contributor: Antoine Lubineau <antoine@lubignon.info>

pkgname=fuc
pkgver=3.2.1
pkgrel=1
pkgdesc="Modern, performance focused unix commands"
arch=('x86_64')
url="https://github.com/SUPERCILEX/fuc"
license=('Apache-2.0')
depends=(
	'glibc'
	'libgcc'
)
makedepends=(
	'cargo'
	'rust'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/SUPERCILEX/fuc/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('c9ee5227aa7344fae0444ff8d1da0c6f74240fea7226796dffc2438cc581aed3')

_commands=('cpz' 'rmz')

prepare() {
	cd "$pkgname-$pkgver"
	cargo fetch --locked --target "$(rustc --print host-tuple)"
	# Yeah, right
	export RUSTC_BOOTSTRAP=1
}

build() {
	cd "$pkgname-$pkgver"
	cargo build "${_commands[@]/#/--package=}" --release --frozen --bins --tests
}

check() {
	cd "$pkgname-$pkgver"
	cargo test "${_commands[@]/#/--package=}" --release --frozen
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm755 \
		"${_commands[@]/#/"target/release/"}" \
		-t "$pkgdir/usr/bin"
}
