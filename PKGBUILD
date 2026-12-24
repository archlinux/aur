# Maintainer: Hans Gaiser <hansg91@email.com>

pkgname=moonshine-bin
pkgver=0.23.0
pkgrel=1
_ferriscope_ver=0.6.3
pkgdesc="Streaming server for Moonlight clients, written in Rust."
arch=('x86_64')
url="https://github.com/hgaiser/moonshine"
license=('BSD-2-Clause')
depends=(
	bash
	bubblewrap
	glibc
	libgcc
	libpipewire
	libxkbcommon
	mesa
	opus
	pipewire
	wayland
	wireplumber
	xorg-xwayland
)
provides=(moonshine)
conflicts=(moonshine)

source=(
	"https://github.com/hgaiser/moonshine/releases/download/v$pkgver/moonshine-v$pkgver-linux-amd64.tar.zst"
	# Only for the ferriscope license texts; the layer itself is prebuilt.
	"ferriscope-$_ferriscope_ver.tar.gz::https://github.com/hgaiser/ferriscope/archive/refs/tags/v$_ferriscope_ver.tar.gz"
)
sha256sums=('7e677136f3ef0504cca73f8ad066985dd518d37c6bfe5ed66ef9b07534539391'
            '13bf0b6d92aece8b5a6e22e46ee07bc8b488b0640a02f905b58d7119392aef8d')

package() {
	cd "$srcdir/moonshine"

	install -Dm755 bin/moonshine "$pkgdir/usr/bin/moonshine"
	install -Dm755 share/moonshine/start-moonshine.sh "$pkgdir/usr/bin/start-moonshine.sh"
	install -Dm755 bin/moonshine-gamescope "$pkgdir/usr/bin/moonshine-gamescope"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "$srcdir/ferriscope-$_ferriscope_ver/LICENSE" \
		"$pkgdir/usr/share/licenses/$pkgname/LICENSE.ferriscope"
	install -Dm644 "$srcdir/ferriscope-$_ferriscope_ver/protocol/ferriscope-swapchain-v1.xml" \
		"$pkgdir/usr/share/licenses/$pkgname/ferriscope-swapchain-v1.xml"
	install -Dm644 share/moonshine/moonshine@.service "$pkgdir/usr/lib/systemd/system/moonshine@.service"
	install -Dm644 share/moonshine/60-moonshine.rules "$pkgdir/usr/lib/udev/rules.d/60-moonshine.rules"
	install -Dm644 share/moonshine/72-moonshine-isolation.rules "$pkgdir/usr/lib/udev/rules.d/72-moonshine-isolation.rules"
	install -Dm755 lib/ferriscope/libferriscope_wsi.so "$pkgdir/usr/lib/ferriscope/libferriscope_wsi.so"
	install -Dm644 share/vulkan/implicit_layer.d/VkLayer_FERRISCOPE_wsi.x86_64.json \
		"$pkgdir/usr/share/vulkan/implicit_layer.d/VkLayer_FERRISCOPE_wsi.x86_64.json"
	install -Dm644 share/moonshine/moonshine-modules.conf "$pkgdir/usr/lib/modules-load.d/moonshine.conf"

	install -Dm644 share/moonshine/50-moonshine-inhibit-sleep.rules "$pkgdir/usr/share/polkit-1/rules.d/50-moonshine-inhibit-sleep.rules"
	install -Dm644 share/moonshine/51-moonshine-power.rules "$pkgdir/usr/share/polkit-1/rules.d/51-moonshine-power.rules"
	install -Dm644 share/moonshine/moonshine-sysusers.conf "$pkgdir/usr/lib/sysusers.d/moonshine.conf"
}
