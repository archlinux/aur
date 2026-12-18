# Maintainer: hyperpuncher
pkgname=darkline-bin
pkgver=0.0.0.dev.288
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
_pkgver="${pkgver/.dev./-dev-}"
_checksums_url='https://anoma.ly/release/darkline/cli/dev/sha256sums'
source_x86_64=("https://anoma.ly/release/darkline/files/baf17b1f0f57b760bc71230f8042dc60c7674e127f9c0c6be64e41e8e4abb503/darkline-${_pkgver}-linux-x64.tar.gz")
source_aarch64=("https://anoma.ly/release/darkline/files/fe99fc975c010baf35e8b097857c8ef7873c943e9e6d0bbededd36858e77440f/darkline-${_pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('baf17b1f0f57b760bc71230f8042dc60c7674e127f9c0c6be64e41e8e4abb503')
sha256sums_aarch64=('fe99fc975c010baf35e8b097857c8ef7873c943e9e6d0bbededd36858e77440f')

package() {
	install -Dm755 "${srcdir}/darkline" "${pkgdir}/usr/bin/darkline"
	install -Dm755 "${srcdir}/darkline-desktop" "${pkgdir}/usr/bin/darkline-desktop"
	install -dm755 "${pkgdir}/usr/share/icons"
	cp -a "${srcdir}/icons/hicolor" "${pkgdir}/usr/share/icons/"
	sed -e 's|@GENERIC@|PDF Reader|' -e 's|@COMMENT@|A fast PDF reader|' \
		"${srcdir}/anomaly.darkline.desktop" |
		install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/anomaly.darkline.desktop"
}
