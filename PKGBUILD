# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="Usable Linux display server that reinvents human-computer interaction for all kinds of XR"

pkgname=stardust-xr-server
pkgver=0.53.1
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/server/
license=(GPL-2.0-only)
depends=(
	"glibc"
	"libgcc"
	vulkan-icd-loader
vulkan-driver
wayland
alsa-lib
openxr
)
makedepends=(
	"cargo"
	"git"
)
source=(
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/server/archive/refs/tags/0.53.1.tar.gz
)
sha256sums=(3144348c29309aed610d4664688b7af30b58f242694382f49bc30a0176e067b3)
options=(!lto !debug)

prepare() {
	cd server-0.53.1

	sed -i 's/ --sync config\/Cargo\.toml//' justfile
    export RUSTUP_TOOLCHAIN=stable
	just vendor
}

build() {
	cd server-0.53.1
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just build-vendored
}

package() {
	cd server-0.53.1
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
