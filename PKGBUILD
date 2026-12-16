# Maintainer: chadsr <git at ross dot ch>

pkgname=openshell-driver-docker
pkgver=0.0.0.r20261216.d56d7f06e86f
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
# TODO: move to release tags when available
_commit=d56d7f06e86fdce727b1145c353d861fd3dfea68 # renovate: datasource=git-refs depName=ai-openshell/desktop packageName=https://github.com/ai-openshell/desktop currentValue=main
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
b2sums=('b9aa43b83b6f5c512fb3b74587377bd467e246d08058da36120d1258b2fdee0ac7f8a7e148da6046dd9087091dd596a3c5241577c8b20c941dfcf19631de59d4')

prepare() {
	cd "desktop-$_commit"
	export RUSTC_WRAPPER=

	cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "desktop-$_commit"
	export CARGO_TARGET_DIR=target
	# sandbox images are tagged by core commit
	_core_rev=$(sed -nE 's/^openshell-core = \{ git = "[^"]+", rev = "([0-9a-f]{40})".*/\1/p' Cargo.toml)
	[[ $_core_rev =~ ^[0-9a-f]{40}$ ]] || {
		echo "core rev not found in Cargo.toml" >&2
		return 1
	}
	export OPENSHELL_IMAGE_TAG=$_core_rev
	export AWS_LC_SYS_USE_SYSTEM=0
	export RUSTC_WRAPPER=

	cargo build --frozen --release -p "$pkgname"
}

check() {
	cd "desktop-$_commit"
	export CARGO_TARGET_DIR=target
	export AWS_LC_SYS_USE_SYSTEM=0
	export RUSTC_WRAPPER=

	cargo test --frozen --lib -p "$pkgname"
}

package() {
	cd "desktop-$_commit"
	# the gateway looks for drivers next to itself
	install -Dm0755 "target/release/$pkgname" "$pkgdir/usr/lib/openshell/$pkgname"
	install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
