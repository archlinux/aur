# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>

pkgname=rapidocrlite
pkgver=5.0.0a16
pkgrel=1
pkgdesc="The lightweight, fast edition of RapidOCR"
arch=('x86_64')
url="https://github.com/RapidAI/RapidOCRLite"
license=('Apache-2.0')
makedepends=('git' 'cmake')
source=("${pkgname}.tar.gz::https://codeload.github.com/RapidAI/RapidOCRLite/tar.gz/refs/tags/v$pkgver")
sha512sums=('40d03d3e712a803fd41da237a67415a5dbbac740e2681e89a3f8fcee617c86b0b62ba335d21ddd9a0f105d69795d5df9e44f9809728902fc7e5064a3f2096984')
options=('staticlibs')

build() {
	cd "$srcdir/RapidOCRLite-$pkgver"

	if [ ! -d "./.git" ]; then
		git init
	fi

	if [ ! -f "./third_party/Vulkan-Headers.git" ]; then
		rm -rf third_party/Vulkan-Headers
		git submodule add https://github.com/KhronosGroup/Vulkan-Headers.git third_party/Vulkan-Headers
		cd third_party/Vulkan-Headers
		git checkout f9973cd
		cd ../..
	fi

	cmake -S . -B build \
		-DCMAKE_BUILD_TYPE=Release \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_INSTALL_LIBDIR=lib \
		-DPPOCR_ENABLE_VULKAN=ON \
		-DPPOCR_BUILD_SHARED=ON \
		-DPPOCR_BUILD_STATIC=ON \
		-DPPOCR_BUILD_EXAMPLES=OFF \
		-DPPOCR_BUILD_TESTS=OFF

	cmake --build build --parallel "$(nproc)"
}

package() {
	cd "$srcdir/RapidOCRLite-$pkgver"

	DESTDIR="$pkgdir" cmake --install build
}
