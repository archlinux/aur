# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact at pml68 dot dev>
# Maintainer: tpaau <tpaau-17db@tutamail.com>

pkgname=chilen-git
pkgver=1.0.2.r0.g59405cc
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
)
makedepends=(
	git
	cargo-nightly
	cmake
)
provides=("chilen")
conflicts=("chilen")
source=("git+${url}.git")
b2sums=(SKIP)

prepare() {
	cd "${srcdir}/chilen"

	export RUSTUP_TOOLCHAIN=nightly
	cargo fetch --locked --target $(rustc --print host-tuple)
}

pkgver() {
	cd "${srcdir}/chilen"
	git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
	cd "${srcdir}/chilen"

	export RUSTUP_TOOLCHAIN=nightly
	export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix ${srcdir}=src"

	# The git version can be considered a development build so the `dev-opts` feature is enabled
	cargo build --release --features mpris --features dev-opts
}

package() {
	cd "${srcdir}/chilen"

	install -Dm755 -t "${pkgdir}/usr/bin/" target/release/chilen

	install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname%-git}/" LICENSE
	install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname%-git}/" LICENSE README.md

	install -Dm644 -t "${pkgdir}/usr/share/applications/" packaging/linux/dev.tpaau.Chilen.desktop
	install -Dm644 -t "${pkgdir}/usr/share/metainfo/" packaging/linux/dev.tpaau.Chilen.metainfo.xml
	install -Dm644 -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/" packaging/icons/dev.tpaau.Chilen.svg
}
