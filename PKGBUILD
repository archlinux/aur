# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="3D window-manager like program for non-egocentric 2D app compatibility"

pkgname=stardust-xr-flatland
pkgver=0.53.0
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/flatland/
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
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/flatland/archive/refs/tags/0.53.0.tar.gz
)
sha256sums=(4e91312d018e73a30fc11645f6b72094b52ff69b6966da0ad494494b53d22a01)
options=(!lto !debug)

prepare() {
	cd flatland-0.53.0

	sed -i 's/ --sync config\/Cargo\.toml//' justfile
    export RUSTUP_TOOLCHAIN=stable
	just vendor
}

build() {
	cd flatland-0.53.0
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just build-vendored
}

package() {
	cd flatland-0.53.0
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
