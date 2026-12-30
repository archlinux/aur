# Maintainer: Schmarni <marnistromer@gmail.com>
# Contributor: Nova King <technobaboo@proton.me>
pkgdesc="Get your 2D input into Stardust XR and spatialize it"

pkgname=stardust-xr-non-spatial-input
pkgver=0.53.0
pkgrel=1
arch=("x86_64" "aarch64")
url=https://github.com/StardustXR/non-spatial-input/
license=(MIT)
depends=(
	"glibc"
	"libgcc"
	stardust-xr-server
libinput
systemd-libs
libxkbcommon
)
makedepends=(
	"cargo"
	"git"
)
source=(
    $pkgname-$pkgver.tar.gz::https://github.com/StardustXR/non-spatial-input/archive/refs/tags/0.53.0.tar.gz
)
sha256sums=(90194b598002272d63a743187fa6eb0dfb58f9f5708515347dc96a6e6a9d41ab)
options=(!lto !debug)

prepare() {
	cd non-spatial-input-0.53.0

	sed -i 's/ --sync config\/Cargo\.toml//' justfile
    export RUSTUP_TOOLCHAIN=stable
	just vendor
}

build() {
	cd non-spatial-input-0.53.0
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=$PWD/target
	just build-vendored
}

package() {
	cd non-spatial-input-0.53.0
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
