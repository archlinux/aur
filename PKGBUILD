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
_raw="https://raw.githubusercontent.com/Mrmayman/quantumlauncher/${_tag}"
_asset_prefix=${pkgname}-${pkgver}

source=(
	"${_asset_prefix}-README.md::${_raw}/README.md"
	"${_asset_prefix}-32x32.png::${_raw}/assets/icon/32x32/ql_logo.png"
	"${_asset_prefix}-128x128.png::${_raw}/assets/icon/128x128/ql_logo.png"
	"${_asset_prefix}-256x256.png::${_raw}/assets/icon/256x256/ql_logo.png"
	"${_asset_prefix}-512x512.png::${_raw}/assets/icon/512x512/ql_logo.png"
	"${_asset_prefix}.desktop::${_raw}/assets/freedesktop/quantum-launcher.desktop"
	"${_asset_prefix}.metainfo.xml::${_raw}/assets/freedesktop/quantum-launcher.metainfo.xml"
)
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/${_tag}/quantum_launcher_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${url}/releases/download/${_tag}/quantum_launcher_linux_aarch64.tar.gz")
source_armv7h=("${pkgname}-${pkgver}-armv7h.tar.gz::${url}/releases/download/${_tag}/quantum_launcher_linux_arm32.tar.gz")

b2sums=(
	'8ba8ddb36e635872e301cb6591ae4fe4bbe4f9cfef1be4cef7f7b63f738d9dabd1e7566ca736d5f42e835ce334ece94863cf9aa20117d14b2d6edf2bbe989841'
	'e76ab4a182252a5670381083695f498a25ebfa838783572acb48e07e703008247155be6d51c865e11f0aac10205f15988922de6b9beab94b63b1ae331ba50742'
	'f2834221807bf43797eba64ff13f297fab23bd8fd45bcb93e184a754c314461583c35fd83e1368d71559451b21acda37915c919f56575498ef412de5b8a8bd03'
	'00b811a5909c1322e85f6d4d9cfa7ada839d0c204050bcc944c9df70fe6bb352ee9c986d446ee602a3036cd93a04e01f1a6b1bd4fe469a78694674b7c11d0b17'
	'6c61d4fd2605b9476f036e02f079d45efb56b99f3c4aba0a89eeccc6648a7271cf4be3b02297c7af53a58bec7b9a36da5e2b91dc74713d082ec4d8e83d4558df'
	'c6706389d2feae55462fa238b06f92706ad4269a2bf4d41192b0469f1b46fec6571992d5324e7c5e1fa633959d4554d3406fb0e54e2e01deb6f9989cdcd77058'
	'53e067b96db42de8b9df4e9108d14e94e1222369c518f43f5d97a4ff2100e9e03ef58640ec0cbe007811326fac8b64e6167b859c3b2daaabc93cee7cea0b80f6'
)
b2sums_x86_64=('63019d4c178b54cb223d62e6d122a29720431b28fdc46104a5284e80362ce96612c58588cf6498905897be5a36ffc01d657c65519d6e991f627248e3a7cd1af9')
b2sums_aarch64=('ff39738ec47e2a5da2736c6aacda1f1b51a0b5dc228ebed449a4f3de7c8b404d8f5586537ccb4c8ec1f6ff76b9bc4c5773e263bda690683945e8a0dcdcc50f5d')
b2sums_armv7h=('b689ed37220a652d1ece70d87e0b47759c03a62c193827172400267db97ce5ed91a0820878e7856a9265cbea962e9e01e8edd81dfea338f46b7acc0456b668df')

package() {
	install -Dm755 quantum_launcher \
		"${pkgdir}/usr/bin/quantum-launcher"

	local _size
	for _size in 32 128 256 512; do
		install -Dm644 "${_asset_prefix}-${_size}x${_size}.png" \
			"${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/io.github.Mrmayman.QuantumLauncher.png"
	done

	install -Dm644 "${_asset_prefix}.desktop" \
		"${pkgdir}/usr/share/applications/quantum-launcher.desktop"

	install -Dm644 "${_asset_prefix}.metainfo.xml" \
		"${pkgdir}/usr/share/metainfo/quantum-launcher.metainfo.xml"

	# Normalize the v0.5.1 AppStream markup.
	sed -z -i -E \
		-e 's|<developer id="io.github.Mrmayman">|<developer id="io.github.mrmayman">|' \
		-e 's|<ul><b[[:space:]]*>([^<]+)</b>([^<]+)</ul>|<ul><li>\1\2</li></ul>|g' \
		-e 's|<ul>([^<]*[^[:space:]<][^<]*)</ul>|<ul><li>\1</li></ul>|g' \
		"${pkgdir}/usr/share/metainfo/quantum-launcher.metainfo.xml"

	install -Dm644 "${_asset_prefix}-README.md" \
		"${pkgdir}/usr/share/doc/${_pkgname}/README.md"
}
