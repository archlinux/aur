# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="Prototype app launchers for Stardust XR"

pkgname=stardust-xr-protostar
pkgver=0.53.0
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/protostar/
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
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/protostar/archive/refs/tags/0.53.0.tar.gz
)
sha256sums=(e46ff192adc8d2aefa371f00209999947f54acce2d98ad5d12ed1dac68380a6d)
options=(!lto !debug)

prepare() {
	cd protostar-0.53.0

	sed -i 's/ --sync config\/Cargo\.toml//' justfile
    export RUSTUP_TOOLCHAIN=stable
	just vendor
}

build() {
	cd protostar-0.53.0
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just build-vendored
}

package() {
	cd protostar-0.53.0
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
