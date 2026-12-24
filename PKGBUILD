# Maintainer: Hans Gaiser <hansg91@email.com>

pkgname=moonshine
pkgver=0.23.0
pkgrel=1
_ferriscope_ver=0.6.3
pkgdesc="Streaming server for Moonlight clients, written in Rust."
arch=('x86_64')
url="https://github.com/hgaiser/moonshine"
license=('BSD-2-Clause')
makedepends=(clang cmake git jq rust)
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
options=(!lto)

source=(
	"$pkgname-$pkgver.tar.gz::https://github.com/hgaiser/moonshine/archive/refs/tags/v$pkgver.tar.gz"
	"ferriscope-$_ferriscope_ver.tar.gz::https://github.com/hgaiser/ferriscope/archive/refs/tags/v$_ferriscope_ver.tar.gz"
)
sha256sums=('ac6f1995c70b66fae5d079e1553b36e58ccad157cc6f9617ed68f4a9fb918934'
            '13bf0b6d92aece8b5a6e22e46ee07bc8b488b0640a02f905b58d7119392aef8d')

build() {
	cd "$srcdir/moonshine-$pkgver"
	cargo build --release --workspace --locked
	# ferriscope's WSI layer, built from the verified source archive. The
	# version must match ferriscope in Cargo.lock.
	FERRISCOPE_SRC="$srcdir/ferriscope-$_ferriscope_ver" \
		DESTDIR="$srcdir/wsi" dist/install-wsi.sh
}

package() {
	cd "$srcdir/moonshine-$pkgver"
	install -Dm755 target/release/moonshine "$pkgdir/usr/bin/moonshine"
	install -Dm755 dist/start-moonshine.sh "$pkgdir/usr/bin/start-moonshine.sh"
	install -Dm755 dist/moonshine-gamescope "$pkgdir/usr/bin/moonshine-gamescope"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "$srcdir/ferriscope-$_ferriscope_ver/LICENSE" \
		"$pkgdir/usr/share/licenses/$pkgname/LICENSE.ferriscope"
	install -Dm644 "$srcdir/ferriscope-$_ferriscope_ver/protocol/ferriscope-swapchain-v1.xml" \
		"$pkgdir/usr/share/licenses/$pkgname/ferriscope-swapchain-v1.xml"
	install -Dm644 dist/moonshine@.service "$pkgdir/usr/lib/systemd/system/moonshine@.service"
	install -Dm644 dist/60-moonshine.rules "$pkgdir/usr/lib/udev/rules.d/60-moonshine.rules"
	install -Dm644 dist/72-moonshine-isolation.rules "$pkgdir/usr/lib/udev/rules.d/72-moonshine-isolation.rules"
	install -Dm644 dist/moonshine-modules.conf "$pkgdir/usr/lib/modules-load.d/moonshine.conf"
	install -Dm644 dist/50-moonshine-inhibit-sleep.rules "$pkgdir/usr/share/polkit-1/rules.d/50-moonshine-inhibit-sleep.rules"
	install -Dm644 dist/51-moonshine-power.rules "$pkgdir/usr/share/polkit-1/rules.d/51-moonshine-power.rules"
	install -Dm644 dist/moonshine-sysusers.conf "$pkgdir/usr/lib/sysusers.d/moonshine.conf"
	cp -a "$srcdir/wsi/usr" "$pkgdir/"
}
