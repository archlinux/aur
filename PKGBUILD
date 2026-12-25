# Maintainer: Scott <158021536+nathawatc@users.noreply.github.com>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=quantumlauncher-bin
pkgver=0.5.1
pkgrel=3
pkgdesc="A simple, powerful Minecraft launcher"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/Mrmayman/quantumlauncher"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
optdepends=('java-runtime: external Java runtime for Minecraft Java Edition')
provides=("quantumlauncher=${pkgver}")
conflicts=('quantumlauncher')
options=('!strip' '!debug')

_pkgname=quantumlauncher

_tag=v${pkgver}

source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/${_tag}/quantum_launcher_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${url}/releases/download/${_tag}/quantum_launcher_linux_aarch64.tar.gz")
source_armv7h=("${pkgname}-${pkgver}-armv7h.tar.gz::${url}/releases/download/${_tag}/quantum_launcher_linux_arm32.tar.gz")

b2sums=('ddcb5d86808e552772fade4b6edccf0f1e143e6da01e36036cf25c9105d79638f0658129c27f59abf91ee071a2b9817aeec2dc16ab50daf2d29266035da77a0b')
b2sums_x86_64=('63019d4c178b54cb223d62e6d122a29720431b28fdc46104a5284e80362ce96612c58588cf6498905897be5a36ffc01d657c65519d6e991f627248e3a7cd1af9')
b2sums_aarch64=('ff39738ec47e2a5da2736c6aacda1f1b51a0b5dc228ebed449a4f3de7c8b404d8f5586537ccb4c8ec1f6ff76b9bc4c5773e263bda690683945e8a0dcdcc50f5d')
b2sums_armv7h=('b689ed37220a652d1ece70d87e0b47759c03a62c193827172400267db97ce5ed91a0820878e7856a9265cbea962e9e01e8edd81dfea338f46b7acc0456b668df')

package() {
	cd "${srcdir}/${_pkgname}-${pkgver}"

	install -Dm755 "${srcdir}/quantum_launcher" \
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
		"${pkgdir}/usr/share/doc/${_pkgname}/README.md"
}
