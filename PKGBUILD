# Maintainer: Scott <158021536+nathawatc@users.noreply.github.com>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=picoforge
pkgver=0.11.0
pkgrel=1
pkgdesc="Desktop tool for configuring and managing Pico FIDO security keys"
arch=('x86_64')
url="https://github.com/librekeys/picoforge"
license=('AGPL-3.0-only')
depends=('pcsclite' 'ccid' 'libxcb' 'libxkbcommon' 'systemd-libs')
makedepends=('cargo' 'xcb-util-keysyms')

_tag=v${pkgver}

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
b2sums=('9a7c0f00ca70abe4c199d1e6b9ad8774dcc241e2a15314b2c7ba2893945bcc3b5f4bc952f408b711ce980d6dd619a1b505fa6dfe2d4157385256802b48162acc')

prepare() {
	cd "${pkgname}-${pkgver}"

	cargo fetch --locked
}

build() {
	cd "${pkgname}-${pkgver}"

	# Keep LTO enabled while making C/C++ static objects linkable.
	export CFLAGS+=" -ffat-lto-objects"
	export CXXFLAGS+=" -ffat-lto-objects"

	cargo build --frozen --release --target-dir target
}

check() {
	cd "${pkgname}-${pkgver}"

	cargo test --frozen --release --target-dir target
}

package() {
	cd "${pkgname}-${pkgver}"

	install -Dm755 target/release/picoforge \
		"${pkgdir}/usr/bin/picoforge"

	install -Dm644 data/in.suyogtandel.picoforge.desktop \
		"${pkgdir}/usr/share/applications/in.suyogtandel.picoforge.desktop"

	install -Dm644 static/appIcons/in.suyogtandel.picoforge.svg \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/in.suyogtandel.picoforge.svg"

	install -Dm644 static/appIcons/in.suyogtandel.picoforge-symbolic.svg \
		"${pkgdir}/usr/share/icons/hicolor/symbolic/apps/in.suyogtandel.picoforge-symbolic.svg"

	install -Dm644 data/in.suyogtandel.picoforge.metainfo.xml \
		"${pkgdir}/usr/share/metainfo/in.suyogtandel.picoforge.metainfo.xml"
}
