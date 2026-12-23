# Maintainer: CosmicHeron <dev cosmicheron com>

pkgname='yamagi-quake2-ref_vk'
pkgver='1.0.13'
pkgrel='1'
arch=('i686' 'x86_64')
pkgdesc='Vulkan renderer for yamagi-quake2'
url='https://github.com/yquake2/ref_vk/'
license=('GPL-2.0-only' 'MIT' 'Unlicense')
depends=('glibc' 'yamagi-quake2' 'sdl3')
makedepends=('vulkan-headers')
optdepends=('vulkan-validation-layers')
_src="${pkgname##*-}-${pkgver}"
source=("${_src}.tar.gz::https://github.com/yquake2/${pkgname##*-}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('f8eaf9db0e4611a8fe2fb7564a24fb018623d3bda9821b7e9989775c78ca3773b0cdf3f8846741e6b7841101942da2ec43b7ae125ecb2c11975dd0c663f0ee8a')

build() {
	make -C "$_src"
}

package() {
	cd "$_src"

	# library
	install -Dm644 'release/ref_vk.so' "${pkgdir}/usr/lib/yamagi-quake2/ref_vk.so"

	# doc
	install -Dm644 'README.md' "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	# license
	install -Dm644 'LICENSE' "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
