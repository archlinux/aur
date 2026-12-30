# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="Apply an offset to launched apps in Stardust XR"

pkgname=stardust-xr-gravity
pkgver=0.53.0
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/gravity/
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
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/gravity/archive/refs/tags/0.53.0.tar.gz
)
sha256sums=(ecbe8677cf1bad539105a016ae35b1c13b0116cbf8c716340178745e71848658)
options=(!lto !debug)

prepare() {
	cd gravity-0.53.0

	sed -i 's/ --sync config\/Cargo\.toml//' justfile
    export RUSTUP_TOOLCHAIN=stable
	just vendor
}

build() {
	cd gravity-0.53.0
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just build-vendored
}

package() {
	cd gravity-0.53.0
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
