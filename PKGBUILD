# Maintainer: Omkar Chandorkar <gotenksIN@aospa.co>

pkgname=realfilter
pkgver=0.1.0
pkgrel=1
pkgdesc="PipeWire AEC and noise suppression plugins with LV2 and offline CLI"
arch=('x86_64')
url="https://github.com/gotenksIN/realfilter"
license=('MIT')
depends=('fftw' 'glibc' 'libgcc' 'libsndfile' 'libpipewire' 'libstdc++' 'pipewire-audio')
makedepends=('clang' 'lld' 'llvm' 'cmake' 'pkgconf' 'lv2')
source=("realfilter-$pkgver.tar.gz::https://github.com/gotenksIN/realfilter/archive/v$pkgver.tar.gz")
sha256sums=('ec248e5abaf2d0b2ad397f49609850d5b05092ce53b974bfe9992acbb185e9e4')

build() {
	cd "$srcdir/realfilter-$pkgver"
	# Upstream requires CMAKE_BUILD_TYPE=Release for its hardening flags; keep Arch's -O2.
	cmake -S . -B build \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_C_FLAGS_RELEASE=-DNDEBUG \
		-DCMAKE_CXX_FLAGS_RELEASE=-DNDEBUG \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_INSTALL_LIBDIR=lib \
		-DRMIC_NATIVE_ARCH=OFF \
		-DCMAKE_C_COMPILER=clang \
		-DCMAKE_CXX_COMPILER=clang++ \
		-DCMAKE_AR=llvm-ar \
		-DCMAKE_RANLIB=llvm-ranlib \
		-DCMAKE_LINKER_TYPE=LLD
	cmake --build build -j"$(nproc)"
}

package() {
	cd "$srcdir/realfilter-$pkgver"
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	rm -f "$pkgdir/usr/share/doc/realtek-mic-effects/LICENSE"
}
