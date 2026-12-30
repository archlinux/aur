# Maintainer: chadsr <git at ross dot ch>

pkgname=openshell-driver-docker
pkgver=0.1.15 # renovate: datasource=github-tags depName=ai-openshell/desktop
pkgrel=1
pkgdesc="Docker-backed compute driver for local and remote OpenShell gateways."
arch=('x86_64' 'aarch64')
url='https://github.com/ai-openshell/desktop'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'cmake' 'git')
optdepends=('docker')
conflicts=('openshell<0.1.13')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('24e476b5f1d812f3c33f14c60b116448d113c8b81a2808d992eeec428499c0e1ed0572eb11c2f9b079e5215d8d47d8a96c54f435a84f84cccf0a9da9fe2d6e62')

prepare() {
	cd "desktop-$pkgver"
	export RUSTC_WRAPPER=

	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "desktop-$pkgver"
	export CARGO_TARGET_DIR=target
	# sandbox images are tagged by release
	export OPENSHELL_IMAGE_TAG=$pkgver
	export AWS_LC_SYS_USE_SYSTEM=0
	export RUSTC_WRAPPER=

	cargo build --frozen --release -p "$pkgname"
}

check() {
	cd "desktop-$pkgver"
	export CARGO_TARGET_DIR=target
	export AWS_LC_SYS_USE_SYSTEM=0
	export RUSTC_WRAPPER=

	cargo test --frozen --lib -p "$pkgname"
}

package() {
	cd "desktop-$pkgver"
	# the gateway looks for drivers next to itself
	install -Dm0755 "target/release/$pkgname" "$pkgdir/usr/lib/openshell/$pkgname"
	install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
