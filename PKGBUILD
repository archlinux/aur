# Maintainer: xifan <xifan2333@gmail.com>
pkgname=fcitx5-vinput-lite-bin
_pkgname=fcitx5-vinput-lite
pkgver=3.0.0
pkgrel=1
pkgdesc="Voice input addon for Fcitx5, built without local ASR (binary release)"
arch=('x86_64')
url="https://github.com/vinput-universe/vinput"
license=('GPL-3.0-only')
depends=('curl' 'fcitx5' 'libarchive' 'libpulse' 'qt6-base' 'systemd-libs')
optdepends=(
	'pipewire-pulse: PulseAudio compatibility layer for PipeWire desktops'
	'pulseaudio: standalone PulseAudio sound server'
	'opus: audio compression for cloud ASR providers'
)
provides=('fcitx5-vinput' 'fcitx5-vinput-bin')
conflicts=('fcitx5-vinput' 'fcitx5-vinput-bin' 'ibus-vinput' 'ibus-vinput-bin' 'ibus-vinput-lite' 'ibus-vinput-lite-bin' 'fcitx4-vinput' 'fcitx4-vinput-lite')
options=(!strip)
install="${pkgname}.install"
source_x86_64=("${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst::https://github.com/vinput-universe/vinput/releases/download/v${pkgver}/${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('9535866fdc4782d665033fe37e2ed383345d9cb87e4dd79fdbb3e6c79a0c65a9')

package() {
	cd "${srcdir}"

	# Extract the pre-built Arch package (skip metadata files)
	tar -xf "${_pkgname}-${pkgver}-1-x86_64.pkg.tar.zst" \
		--exclude='.BUILDINFO' \
		--exclude='.MTREE' \
		--exclude='.PKGINFO' \
		-C "${pkgdir}/"
}
