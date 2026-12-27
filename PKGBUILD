# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact at pml68 dot dev>
# Maintainer: tpaau <tpaau-17db@tutamail.com>

pkgname=chilen
pkgver=1.0.1
pkgrel=1
pkgdesc="Fully offline, blazingly fast music player for your library"
arch=(x86_64)
url="https://github.com/Chilen-dev/chilen"
license=('GPL-3.0-or-later')
depends=(
	wayland
	libxkbcommon
	alsa-lib
	glibc
	libgcc
	hicolor-icon-theme
)
makedepends=(
	git
	cargo-nightly
	cmake
)
source=("chilen::git+${url}#tag=v${pkgver}")
b2sums=('db938bef3d7fd94c7b05fef85cf622df211baa7c7f00b39f62824732cefdcecb95be547e04af5ff02bea7714a635b927ce56874e63813157d899afa254ceae0c')

prepare() {
	cd "${srcdir}/chilen"

	export RUSTUP_TOOLCHAIN=nightly
	cargo fetch --locked --target $(rustc --print host-tuple)
}

build() {
	cd "${srcdir}/chilen"

	export RUSTUP_TOOLCHAIN=nightly
	export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix $srcdir=src"

	cargo build --release --features mpris
}

package() {
	cd "${srcdir}/chilen"

	install -Dm755 -t "${pkgdir}/usr/bin/" target/release/chilen

	install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" LICENSE
	install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}/" LICENSE README.md

	install -Dm644 -t "${pkgdir}/usr/share/applications/" packaging/linux/dev.tpaau.Chilen.desktop
	install -Dm644 -t "${pkgdir}/usr/share/metainfo/" packaging/linux/dev.tpaau.Chilen.metainfo.xml
	install -Dm644 -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/" packaging/icons/dev.tpaau.Chilen.svg
}
