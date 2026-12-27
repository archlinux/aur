# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact at pml68 dot dev>
# Maintainer: tpaau <tpaau-17db@tutamail.com>

pkgname=chilen
pkgver=1.0.2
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
	cargo-nightly
	cmake
)
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('da78f47180bc2cbcc28fcea81c7dbcd002e61b9f39cfcf09156ae3d5cdb87e3f639e89f5614b7203e871dfcee457d36d6b78181affab712344c2458e4eb99d57')

prepare() {
	cd "${srcdir}/chilen-${pkgver}"

	export RUSTUP_TOOLCHAIN=nightly
	cargo fetch --locked --target $(rustc --print host-tuple)
}

build() {
	cd "${srcdir}/chilen-${pkgver}"

	export RUSTUP_TOOLCHAIN=nightly
	export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix $srcdir=src"

	cargo build --release --features mpris
}

package() {
	cd "${srcdir}/chilen-${pkgver}"

	install -Dm755 -t "${pkgdir}/usr/bin/" target/release/chilen

	install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" LICENSE
	install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}/" LICENSE README.md

	install -Dm644 -t "${pkgdir}/usr/share/applications/" packaging/linux/dev.tpaau.Chilen.desktop
	install -Dm644 -t "${pkgdir}/usr/share/metainfo/" packaging/linux/dev.tpaau.Chilen.metainfo.xml
	install -Dm644 -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/" packaging/icons/dev.tpaau.Chilen.svg
}
