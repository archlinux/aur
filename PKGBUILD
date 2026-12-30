# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="Universal minimization of all Stardust objects onto your wrist"

pkgname=stardust-xr-black-hole
pkgver=0.53.0
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/black-hole/
license=(MIT)
depends=(
	"glibc"
	"libgcc"
	stardust-xr-server
)
makedepends=(
	"cargo"
	"git"
)
source=(
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/black-hole/archive/refs/tags/0.53.0.tar.gz
)
sha256sums=(72336f55aa0540925516c9c7b1e3035325a30a2cb9e1426550cfe57c73c21627)
options=(!lto !debug)

prepare() {
	cd black-hole-0.53.0

	sed -i 's/ --sync config\/Cargo\.toml//' justfile
    export RUSTUP_TOOLCHAIN=stable
	just vendor
}

build() {
	cd black-hole-0.53.0
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just build-vendored
}

package() {
	cd black-hole-0.53.0
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just rootdir="$pkgdir" prefix="/usr" install
    install -Dm644 \
	    LICENSE \
	    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 \
	    README.md \
	    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
