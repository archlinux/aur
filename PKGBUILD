# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact at pml68 dot dev>
# Maintainer: tpaau <tpaau-17db@tutamail.com>

pkgname=chilen
pkgver=1.0.0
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
b2sums=('ede550623925e58ba1ecbbd0fe65164973d444f11df0c8f5de5e4b731f0c0d778e18c11f15cb9ba7849d6cae424dc5684c184c0c8f89ebc862d90be3454cdab3')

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
