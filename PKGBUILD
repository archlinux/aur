# Maintainer: hyperpuncher
pkgname=baku-bin
pkgver=0.7.4
pkgrel=1
pkgdesc='Headless Blender CLI and MCP server for agents'
arch=('x86_64')
url='https://github.com/anomalyco/baku'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++')
optdepends=(
	'vulkan-icd-loader: EEVEE and Workbench GPU rendering'
	'vulkan-driver: Vulkan GPU driver for EEVEE and Workbench'
	'nvidia-utils: Cycles CUDA/OptiX rendering and GPU denoising'
	'hip-runtime-amd: Cycles HIP rendering and AMD GPU denoising'
	'level-zero-loader: Intel oneAPI/SYCL GPU denoising'
)
provides=("baku=${pkgver}")
conflicts=('baku')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/baku-${pkgver}-linux-x64.tar.zst")
sha256sums_x86_64=('1a0c4fd8343372ab233e60a22f43fc975f1ecf2df6f3871d050d5a242745ebbe')

package() {
	# Keep the upstream layout and private libraries together for relative RPATHs.
	install -dm755 "${pkgdir}/opt/baku" "${pkgdir}/usr/bin" \
		"${pkgdir}/usr/share/licenses/${pkgname}"
	cp -a "${srcdir}/baku-${pkgver}-linux-x64/." "${pkgdir}/opt/baku/"
	ln -s /opt/baku/bin/ba "${pkgdir}/usr/bin/ba"
	ln -s /opt/baku/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	ln -s /opt/baku/lib/license "${pkgdir}/usr/share/licenses/${pkgname}/third-party"
}
