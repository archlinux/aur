# Maintainer: Kirill Zhumarin <kirill.zhumarin@gmail.com>
pkgname=ptr89-git
pkgver=3.2.1.r0.g04e892f
pkgrel=1
pkgdesc='Binary pattern finder for ARM, Thumb and C166'
arch=(x86_64)
url='https://github.com/siemens-mobile-hacks/ptr89'
license=(MIT)
depends=(glibc libgcc libstdc++)
makedepends=(cmake git nlohmann-json)
provides=("ptr89=$pkgver")
conflicts=(ptr89)
source=(
	"git+$url"
	git+https://github.com/p-ranav/argparse.git
	git+https://github.com/gabime/spdlog.git
	git+https://github.com/marzer/tomlplusplus.git
	git+https://github.com/catchorg/Catch2.git
)
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP' 'SKIP')

pkgver() {
	cd ptr89
	git describe --long --tags --match 'v[0-9]*' --abbrev=7 | sed 's/^v//;s/-/\.r/;s/-/./g'
}

prepare() {
	cd ptr89
	local module
	for module in argparse spdlog tomlplusplus Catch2; do
		git config "submodule.third_party/$module.url" "$srcdir/$module"
	done
	git -c protocol.file.allow=always submodule update --init third_party/{argparse,spdlog,tomlplusplus,Catch2}
}

build() {
	cmake -B build -S ptr89 \
		-DCMAKE_BUILD_TYPE=RelWithDebInfo \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DBUILD_TESTS=ON
	cmake --build build --parallel "$(nproc)"
}

check() {
	ctest --test-dir build --output-on-failure
}

package() {
	DESTDIR="$pkgdir" cmake --install build
	install -Dm644 ptr89/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	local module
	for module in argparse spdlog tomlplusplus; do
		install -Dm644 "ptr89/third_party/$module/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.$module"
	done
	install -Dm644 /usr/share/licenses/nlohmann-json/LICENSE.MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE.json"
}
