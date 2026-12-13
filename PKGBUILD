# Maintainer: xifan <xifan2333@gmail.com>
pkgname=ibus-vinput-lite-bin
_pkgname=ibus-vinput-lite
pkgver=3.0.1
pkgrel=1
pkgdesc="Cloud voice input for IBus, built without local ASR (binary release)"
arch=('x86_64')
url="https://github.com/vinput-universe/vinput"
license=('GPL-3.0-only')
depends=('curl' 'ibus' 'libarchive' 'libpulse' 'qt6-base' 'systemd-libs')
optdepends=(
	'pipewire-pulse: PulseAudio compatibility layer for PipeWire desktops'
	'pulseaudio: standalone PulseAudio sound server'
	'opus: audio compression for cloud ASR providers'
)
provides=('ibus-vinput' 'ibus-vinput-bin')
conflicts=('ibus-vinput' 'ibus-vinput-bin' 'fcitx5-vinput' 'fcitx5-vinput-bin' 'fcitx5-vinput-lite' 'fcitx5-vinput-lite-bin' 'fcitx4-vinput' 'fcitx4-vinput-lite')
options=(!strip)
install="${pkgname}.install"
source_x86_64=("${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst::https://github.com/vinput-universe/vinput/releases/download/v${pkgver}/${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('29fa5a59bde6924afcd89f11690cf25a64dd3217291f185408dc316cea5d8186')

package() {
	cd "${srcdir}"

	# Extract the pre-built Arch package (skip metadata files)
	tar -xf "${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst" \
		--exclude='.BUILDINFO' \
		--exclude='.MTREE' \
		--exclude='.PKGINFO' \
		-C "${pkgdir}/"
}
