# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="A quick launcher mounted to your palm or controller for Stardust XR"

pkgname=stardust-xr-palm-launcher
pkgver=0.53.1
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/palm-launcher/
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
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/palm-launcher/archive/refs/tags/0.53.1.tar.gz
)
sha256sums=(ee13a7b606881fb25bb92f7d9774348712619d590665e09da9dca1441f12465c)
options=(!lto !debug)

prepare() {
	cd palm-launcher-0.53.1

	sed -i 's/ --sync config\/Cargo\.toml//' justfile
    export RUSTUP_TOOLCHAIN=stable
	just vendor
}

build() {
	cd palm-launcher-0.53.1
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just build-vendored
}

package() {
	cd palm-launcher-0.53.1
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
