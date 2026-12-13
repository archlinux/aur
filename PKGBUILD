# Maintainer: xifan <xifan2333@gmail.com>
pkgname=ibus-vinput-bin
_pkgname=ibus-vinput
pkgver=3.0.0
pkgrel=1
pkgdesc="Offline and cloud voice input for IBus with optional OpenAI-compatible postprocess (binary release)"
arch=('x86_64')
url="https://github.com/vinput-universe/vinput"
license=('GPL-3.0-only')
depends=('curl' 'ibus' 'libarchive' 'libpulse' 'qt6-base' 'systemd-libs')
optdepends=(
	'pipewire-pulse: PulseAudio compatibility layer for PipeWire desktops'
	'pulseaudio: standalone PulseAudio sound server'
	'opus: audio compression for cloud ASR providers'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}" 'ibus-vinput-lite' 'ibus-vinput-lite-bin' 'fcitx5-vinput' 'fcitx5-vinput-bin' 'fcitx5-vinput-lite' 'fcitx5-vinput-lite-bin' 'fcitx4-vinput' 'fcitx4-vinput-lite')
options=(!strip)
install="${pkgname}.install"
source_x86_64=("${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst::https://github.com/vinput-universe/vinput/releases/download/v${pkgver}/${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('b31290ee823c4dc95d18988faaa5567a5dd723689aa898a77daf500aad666750')

package() {
	cd "${srcdir}"

	# Extract the pre-built Arch package (skip metadata files)
	tar -xf "${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst" \
		--exclude='.BUILDINFO' \
		--exclude='.MTREE' \
		--exclude='.PKGINFO' \
		-C "${pkgdir}/"
}
