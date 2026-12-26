# Maintainer: hyperpuncher
pkgname=darkline-bin
pkgver=1.6.3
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
sha256sums_x86_64=('88d3bd6125457a5036a028e1aacfc9bb492ec9e2e14a8ab9a0d57c52778f95ca')
sha256sums_aarch64=('03d874331daa0007480b696b29271b65e71da97af0c45d86bd40ca73357d06e8')

package() {
	install -Dm755 "${srcdir}/darkline" "${pkgdir}/usr/bin/darkline"
	install -Dm755 "${srcdir}/darkline-desktop" "${pkgdir}/usr/bin/darkline-desktop"
	install -dm755 "${pkgdir}/usr/share/icons"
	cp -a "${srcdir}/icons/hicolor" "${pkgdir}/usr/share/icons/"
	sed -e 's|@GENERIC@|PDF Reader|' -e 's|@COMMENT@|A fast PDF reader|' \
		"${srcdir}/anomaly.darkline.desktop" |
		install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/anomaly.darkline.desktop"
}
