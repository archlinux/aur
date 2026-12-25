# Maintainer: Scott <158021536+nathawatc@users.noreply.github.com>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=quantumlauncher
pkgver=0.5.1
pkgrel=2
pkgdesc="A simple, powerful Minecraft launcher"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/Mrmayman/quantumlauncher"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
makedepends=('cargo')
optdepends=('java-runtime: external Java runtime for Minecraft Java Edition')
conflicts=('quantumlauncher-bin')

_tag=v${pkgver}

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")

b2sums=(
	'ddcb5d86808e552772fade4b6edccf0f1e143e6da01e36036cf25c9105d79638f0658129c27f59abf91ee071a2b9817aeec2dc16ab50daf2d29266035da77a0b'
)

prepare() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	cargo fetch --locked
}

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	# Keep LTO enabled while making C/C++ static objects linkable.
	export CFLAGS+=" -ffat-lto-objects"
	export CXXFLAGS+=" -ffat-lto-objects"

	cargo build --frozen --release --package quantum_launcher \
		--target-dir target \
		--no-default-features \
		--features wgpu
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	install -Dm755 target/release/quantum_launcher \
		"${pkgdir}/usr/bin/quantum-launcher"

	local _size
	for _size in 32 128 256 512; do
		install -Dm644 "assets/icon/${_size}x${_size}/ql_logo.png" \
			"${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/io.github.Mrmayman.QuantumLauncher.png"
	done

	install -Dm644 assets/freedesktop/quantum-launcher.desktop \
		"${pkgdir}/usr/share/applications/quantum-launcher.desktop"

	install -Dm644 assets/freedesktop/quantum-launcher.metainfo.xml \
		"${pkgdir}/usr/share/metainfo/quantum-launcher.metainfo.xml"

	# Normalize the v0.5.1 AppStream markup.
	sed -z -i -E \
		-e 's|<developer id="io.github.Mrmayman">|<developer id="io.github.mrmayman">|' \
		-e 's|<ul><b[[:space:]]*>([^<]+)</b>([^<]+)</ul>|<ul><li>\1\2</li></ul>|g' \
		-e 's|<ul>([^<]*[^[:space:]<][^<]*)</ul>|<ul><li>\1</li></ul>|g' \
		"${pkgdir}/usr/share/metainfo/quantum-launcher.metainfo.xml"

	install -Dm644 README.md \
		"${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
