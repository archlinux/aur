# Maintainer: Omkar Chandorkar <gotenksIN@aospa.co>

pkgname=realfilter
pkgver=0.3.1
pkgrel=1
pkgdesc="PipeWire AEC and noise suppression plugins with LV2, offline CLI and settings window"
arch=('x86_64')
url="https://github.com/gotenksIN/realfilter"
license=('MIT')
depends=('fftw' 'glibc' 'libgcc' 'libsndfile' 'libpipewire' 'libstdc++' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'pipewire-audio' 'wayland')
optdepends=('vulkan-icd-loader: GPU drawing for realfilter-gui')
makedepends=('clang' 'lld' 'llvm' 'cmake' 'pkgconf' 'lv2')
# realfilter-gui is a Rust binary that the release workflow builds and attaches to each release.
# The workflow fills in its checksum when it publishes this recipe to the AUR.
source=("realfilter-$pkgver.tar.gz::https://github.com/gotenksIN/realfilter/archive/v$pkgver.tar.gz"
        "realfilter-gui-$pkgver::https://github.com/gotenksIN/realfilter/releases/download/v$pkgver/realfilter-gui-$pkgver-x86_64-linux-gnu")
sha256sums=('c4151f0d82ad2cca7b5040b8f750954d4c74cfb27099ab90de0b4b5b17e23530'
            '2fe51ca853e607fc71f7f529530bfcb37065eb24b27d46b0d27562c36e1f5475')

build() {
	cd "$srcdir/realfilter-$pkgver"
	# Upstream requires CMAKE_BUILD_TYPE=Release for its hardening flags; keep Arch's -O2.
	cmake -S . -B build \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_C_FLAGS_RELEASE=-DNDEBUG \
		-DCMAKE_CXX_FLAGS_RELEASE=-DNDEBUG \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_INSTALL_LIBDIR=lib \
		-DRF_NATIVE_ARCH=OFF \
		-DCMAKE_C_COMPILER=clang \
		-DCMAKE_CXX_COMPILER=clang++ \
		-DCMAKE_AR=llvm-ar \
		-DCMAKE_RANLIB=llvm-ranlib \
		-DCMAKE_LINKER_TYPE=LLD \
		-DRF_GUI_BINARY="$srcdir/realfilter-gui-$pkgver"
	cmake --build build -j"$(nproc)"
}

package() {
	cd "$srcdir/realfilter-$pkgver"
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	rm -f "$pkgdir/usr/share/doc/realfilter/LICENSE"
}
