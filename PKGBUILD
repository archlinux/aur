# Maintainer: Omkar Chandorkar <gotenksIN@aospa.co>

pkgname=realfilter
pkgver=0.3.0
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
sha256sums=('ce5796a7098c867ce0f8564f2b4a16362abea0befbd04ed15276afda43fce6c6'
            'f17bdbe0f0a4dd8641cad8ed3f302500dc60567b67737d15ef342a738cd0c378')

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
