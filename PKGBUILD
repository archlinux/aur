# Maintainer:
pkgname=pdfium-binaries-v8
pkgver=8193
pkgrel=1
pkgdesc='PDFium binaries with V8 and XFA built with scripts from pdfium-binaries'
arch=('x86_64')
url='https://github.com/bblanchon/pdfium-binaries'
license=('Apache')
makedepends=('git' 'ninja' 'cmake' 'pkgconf' 'python' 'procps-ng' 'lsb-release')
provides=('libpdfium')
conflicts=('libpdfium-nojs' 'pdfium-binaries')

source=(
	"https://github.com/bblanchon/pdfium-binaries/archive/refs/tags/chromium/${pkgver}.tar.gz"
	"001-apt-get.patch"
	"002-unsupported.patch"
	"003-apt-update.patch"
)

sha512sums=(
	"66441d99e75d1fdc9df639db19e6ea8c6a144c514ca2d89ab5076cf493b56190db91dd70963f54cd293e88f9a97fab2100e949f5325799c21f31fe0002bb1a6a"
	"0c4ed07b16daa98b9ea2477b5ad0e5e7c62d93ce496eec8d4eaaa36d8589a7e2ef375d0830dd07cb883c73df479cac53a6a0a78958ae086b0a1ff87ba910f195"
	"3052f283dccdb84a14eb9448ec9a686d1e6212b31fc8e3610a0f73cdd3f105f0652fa73f020fcb33df643db5ce16b70d0afae830f3521c79b7ed3d90352d747c"
	"d9b3477fee0ec3e60fcff5aabb3bf40cadc1b99fd1aa5caaee37ac06e8c05c94b9e9a312ca7ac7c695b641dca03214820e0e6c0bf02c6c4f460131b414464305"
)

prepare() {
	cd "${srcdir}"/pdfium-binaries-chromium-${pkgver}
	patch --forward --strip=1 --input="${srcdir}/001-apt-get.patch"
	patch --forward --strip=1 --input="${srcdir}/002-unsupported.patch"
}

build() {
	cp 003-apt-update.patch "${srcdir}"/pdfium-binaries-chromium-${pkgver}
	cd "${srcdir}"/pdfium-binaries-chromium-${pkgver}
	./build.sh -b chromium/${pkgver} -j linux x64
}

package() {
	local _src_dir="${srcdir}"/pdfium-binaries-chromium-${pkgver}
	install -Dm644 ${_src_dir}/staging/LICENSE "${pkgdir}"/usr/share/licenses/pdfium/LICENSE
	install -Dm644 ${_src_dir}/staging/PDFiumConfig.cmake "${pkgdir}"/usr/lib/cmake/PDFium/PDFiumConfig.cmake
	cp -ar ${_src_dir}/staging/include "${pkgdir}"/usr
	cp -ar ${_src_dir}/staging/lib "${pkgdir}"/usr
}
