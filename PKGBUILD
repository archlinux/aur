# Maintainer: hyperpuncher
pkgname=darkline-bin
pkgver=1.5.8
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
sha256sums_x86_64=('ffd02395c2a020e4f31b3322e67aa408e9e05d968942518b98b97cf30b44f944')
sha256sums_aarch64=('dbef4aeefbb5fc5c03ddb08eedd4e2230e7935b240e4c0815b524c2a2c8daa7e')

package() {
	install -Dm755 "${srcdir}/darkline" "${pkgdir}/usr/bin/darkline"
	install -Dm755 "${srcdir}/darkline-desktop" "${pkgdir}/usr/bin/darkline-desktop"
	install -dm755 "${pkgdir}/usr/share/icons"
	cp -a "${srcdir}/icons/hicolor" "${pkgdir}/usr/share/icons/"
	sed -e 's|@GENERIC@|PDF Reader|' -e 's|@COMMENT@|A fast PDF reader|' \
		"${srcdir}/anomaly.darkline.desktop" |
		install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/anomaly.darkline.desktop"
}
