# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="Wayland implementation for Stardust XR"

pkgname=stardust-xr-wayland-service
pkgver=0.53.0
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/wayland-service/
license=(GPL-2.0-only)
depends=(
	"glibc"
	"libgcc"
	stardust-xr-server
vulkan-icd-loader
vulkan-driver
)
makedepends=(
	"cargo"
	"git"
)
source=(
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/wayland-service/archive/refs/tags/0.53.0.tar.gz
)
sha256sums=(4ee156b5cdfa910a25d91a113a58c03b68be9a4759e885a8f753f235af4bbeda)
options=(!lto !debug)

prepare() {
	cd wayland-service-0.53.0

	sed -i 's/ --sync config\/Cargo\.toml//' justfile
    export RUSTUP_TOOLCHAIN=stable
	just vendor
}

build() {
	cd wayland-service-0.53.0
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just build-vendored
}

package() {
	cd wayland-service-0.53.0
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
