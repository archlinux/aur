# Maintainer: xifan <xifan2333@gmail.com>
pkgname=fcitx5-vinput-bin
_pkgname=fcitx5-vinput
pkgver=3.0.0
pkgrel=1
pkgdesc="Offline voice input addon for Fcitx5 with optional OpenAI-compatible postprocess"
arch=('x86_64')
url="https://github.com/vinput-universe/vinput"
license=('GPL-3.0-only')
depends=('curl' 'fcitx5' 'libarchive' 'libpulse' 'qt6-base' 'systemd-libs')
optdepends=(
	'pipewire-pulse: PulseAudio compatibility layer for PipeWire desktops'
	'pulseaudio: standalone PulseAudio sound server'
	'opus: audio compression for cloud ASR providers'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}" 'fcitx5-vinput-lite' 'fcitx5-vinput-lite-bin' 'ibus-vinput' 'ibus-vinput-bin' 'ibus-vinput-lite' 'ibus-vinput-lite-bin' 'fcitx4-vinput' 'fcitx4-vinput-lite')
options=(!strip)
install="${pkgname}.install"
source_x86_64=("${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst::https://github.com/vinput-universe/vinput/releases/download/v${pkgver}/${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('ba1c10fee17ceb20d5ac4463f47eac93abed73f6eb2033eb80a35a13410b9280')

package() {
	cd "${srcdir}"

	# Extract the pre-built Arch package (skip metadata files)
	tar -xf "${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst" \
		--exclude='.BUILDINFO' \
		--exclude='.MTREE' \
		--exclude='.PKGINFO' \
		-C "${pkgdir}/"
}
