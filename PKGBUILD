# Maintainer: hyperpuncher
pkgname=darkline-bin
pkgver=1.7.4
pkgrel=1
pkgdesc='Native PDF reader, editor, and CLI built in Rust'
arch=('x86_64' 'aarch64')
url='https://github.com/anomalyco/darkline'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'hicolor-icon-theme')
optdepends=(
	'vulkan-icd-loader: GPU-accelerated PDF rendering'
	'vulkan-driver: Vulkan GPU driver for GPU-accelerated rendering'
	'wayland: Wayland display support'
	'libxkbcommon: keyboard input on Wayland and X11'
	'libxkbcommon-x11: keyboard input on X11'
	'fontconfig: system font discovery'
	'libx11: X11 display support'
	'libxcursor: X11 cursor themes'
	'xdg-desktop-portal: native file dialogs and printing'
)
provides=("darkline=${pkgver}")
conflicts=('darkline')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/darkline-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/darkline-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('cf6925e6d4a639da09017632f6a3178f256c7f8f6b20b34ef96de58dcfbb3100')
sha256sums_aarch64=('e98fdb7ae461f3ac336e1d956a118d5e30f52628d2b0767eee270e75c00ea37d')

package() {
	install -Dm755 "${srcdir}/darkline" "${pkgdir}/usr/bin/darkline"
	install -Dm755 "${srcdir}/darkline-desktop" "${pkgdir}/usr/bin/darkline-desktop"
	install -dm755 "${pkgdir}/usr/share/icons"
	cp -a "${srcdir}/icons/hicolor" "${pkgdir}/usr/share/icons/"
	sed -e 's|@GENERIC@|PDF Reader|' -e 's|@COMMENT@|A fast PDF reader|' \
		"${srcdir}/anomaly.darkline.desktop" |
		install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/anomaly.darkline.desktop"
}
