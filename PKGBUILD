# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="See the stars! Simple Stardust XR overlay setup."

pkgname=stardust-xr-telescope
pkgver=0.53.0
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/bootstrap/
license=(MIT)
depends=(
	"glibc"
	"libgcc"
	bash
stardust-xr-server
stardust-xr-wayland-service
xwayland-satellite
stardust-xr-non-spatial-input
stardust-xr-gravity
stardust-xr-protostar
stardust-xr-palm-launcher
stardust-xr-solar-sailer
stardust-xr-comet
)
makedepends=(
	"cargo"
	"git"
)
source=(
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/bootstrap/archive/refs/tags/0.53.0.tar.gz
)
sha256sums=(9e9b2ed43f8c514d6ce492bfa2a3743e613e586aca254608e63accc6f161266f)
options=(!lto !debug)

prepare() {
	cd bootstrap-0.53.0

	# arch doesn't use libexec
	sed -i 's|"{{ base-dir / "libexec" / "telescope_startup" }}"|"{{ base-dir / "lib" / "telescope" / "startup" }}"|' telescope/justfile
	sed -i 's|/usr/libexec/telescope_startup|/usr/lib/telescope/startup|' telescope/scripts/telescope
}

# build() {
# 	cd bootstrap-0.53.0
#     export RUSTUP_TOOLCHAIN=stable
#     export CARGO_TARGET_DIR=$PWD/target
# 	just build-vendored
# }

package() {
	cd bootstrap-0.53.0
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just rootdir="$pkgdir" prefix="/usr" telescope/install
    # install -Dm755 \
    #  telescope/scripts/telescope_startup \
    #  "$pkgdir/usr/lib/$pkgname/startup"
    install -Dm644 \
	    LICENSE \
	    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 \
	    README.md \
	    "$pkgdir/usr/share/doc/$pkgname/README.md"
}
