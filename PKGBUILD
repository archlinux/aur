# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>

pkgname=rapidocrlite
pkgver=5.0.0a17
pkgrel=1
pkgdesc="The lightweight, fast edition of RapidOCR"
arch=('x86_64')
url="https://github.com/RapidAI/RapidOCRLite"
license=('Apache-2.0')
makedepends=('git' 'cmake')
source=("${pkgname}.tar.gz::https://codeload.github.com/RapidAI/RapidOCRLite/tar.gz/refs/tags/v$pkgver")
sha512sums=('8dce14d6e3bce86c9679c867182ea9b976582b195287d8bcfdfab6b5b1583a4d5c9fa014e607c461910a2508b8bdbd935a536c0b34c048f0415e2299827adff5')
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
