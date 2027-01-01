# Maintainer: hyperpuncher
pkgname=bleed-bin
pkgver=0.1.0alpha.14
pkgrel=1
pkgdesc='Design tool for layout, photo editing, live shaders, and code on one canvas'
arch=('x86_64')
url='https://github.com/R44VC0RP/bleed'
license=('MIT')
depends=(
	'cairo'
	'fontconfig'
	'freetype2'
	'glib2'
	'glibc'
	'harfbuzz'
	'hicolor-icon-theme'
	'libgcc'
	'libstdc++'
	'libxcb'
	'libxkbcommon'
	'pango'
	'wayland'
)
optdepends=(
	'vulkan-icd-loader: GPU-accelerated canvas rendering'
	'vulkan-driver: Vulkan GPU driver for GPU-accelerated rendering'
	'chromium: headless browser renderer for bleed render --renderer browser'
)
provides=("bleed=${pkgver}")
conflicts=('bleed')
options=('!strip' '!debug')
_release="v${pkgver/alpha/-alpha}"
_release="${_release/beta/-beta}"
_release="${_release/rc/-rc}"
source_x86_64=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/${_release}/Bleed-linux-x86_64.tar.gz")
sha256sums_x86_64=('a5cc72ebc91912754966d9d088b3d6ad77bcb33bbb3ac203b684a4408e48f7a7')

package() {
	local root="${srcdir}/Bleed.AppDir/usr"
	install -Dm755 -t "${pkgdir}/usr/bin" "${root}/bin/bleed" "${root}/bin/bleed-desktop"
	install -dm755 "${pkgdir}/usr/share"
	cp -a -t "${pkgdir}/usr/share" "${root}/share/"{applications,bleed,icons,mime}
	install -Dm644 "${root}/share/bleed/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "${root}/share/bleed/public/icons/LICENSES.txt" \
		"${pkgdir}/usr/share/licenses/${pkgname}/icons-LICENSES.txt"
	install -Dm644 "${root}/share/bleed/public/fonts/LICENSES.txt" \
		"${pkgdir}/usr/share/licenses/${pkgname}/fonts-LICENSES.txt"
}
