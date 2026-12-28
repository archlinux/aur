# Yet Another Cisco Connect AUR PKGBUILD.
#
# This file is a TEMPLATE rendered by .github/workflows/aur.yml before being
# pushed to AUR. The ${...} placeholders are substituted at publish time.
# Do NOT edit the rendered values on AUR by hand — regenerate via the
# workflow instead.
#
# Local sanity check — the template cannot be handed to namcap or makepkg
# directly (placeholder pkgver/checksums); render it first. See the
# "本地检查 PKGBUILD" section in docs/RELEASE.md for the command.
#
# This is a -bin package: it downloads the upstream .deb produced by the
# Release workflow and repackages its filesystem tree for pacman. Both
# architectures come from one PKGBUILD via per-arch source/checksum arrays.
#
# Maintainer: Iewnfod <iewnfoddd@outlook.com>

pkgname=yet-another-cisco-connect-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Multi-profile Cisco Secure Client (AnyConnect) client with a local SOCKS5 proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/iewnfod/yet-another-cisco-connect"
license=('MPL-2.0')

# Translated from the binary's ELF NEEDED list (printed by the Release
# workflow's "Check .deb linkage" step). webkit2gtk-4.1 also provides
# libsoup-3.0 and libjavascriptcoregtk-4.1.
# libssl and libxml2 are NOT listed: the release build links them statically,
# because their sonames differ between the Ubuntu build host and Arch.
depends=(
	'webkit2gtk-4.1'
	'gtk3'
	'dbus'
	'zlib'
	'hicolor-icon-theme'
)
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
optdepends=(
	'1password-cli: read credentials from 1Password'
)

# Asset names follow tauri-bundler: {productName}_{version}_{arch}.deb with
# dpkg arches (amd64/arm64).
source_x86_64=("${pkgname}-${pkgver}-amd64.deb::${url}/releases/download/v${pkgver}/yet-another-cisco-connect_${pkgver}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-arm64.deb::${url}/releases/download/v${pkgver}/yet-another-cisco-connect_${pkgver}_arm64.deb")
sha256sums_x86_64=('790010bf4a42a26b618493cb5517c2f88340629eaaf619efbf98d2fd1d6ea711')
sha256sums_aarch64=('9d27195eb97756b69ccfbd8037b38e5ffbc13791e6d7368bcb99fed4bf684756')

# No arch-independent sources — empty arrays keep makepkg's parser happy.
source=()
sha256sums=()

# A .deb is an ar(1) archive, not a tarball — stop makepkg from auto-extracting.
noextract=("${pkgname}-${pkgver}-"*.deb)

package() {
	# Extract the .deb's data.tar.<comp> member into a scratch dir, then move
	# its usr/ tree into $pkgdir. bsdtar reads .deb natively.
	cd "${srcdir}"

	local scratch="${srcdir}/_unpacked"
	rm -rf "${scratch}"
	mkdir "${scratch}"

	# The download lands under the filename on the LEFT of the `::` in each
	# source_* entry; strip the "::url" suffix to get it.
	local entry="${source_x86_64[0]:-${source_aarch64[0]}}"
	local deb="${entry%%::*}"

	# 'data.tar.*' is quoted so the shell does not expand it; bsdtar matches
	# it against the members inside the .deb.
	bsdtar -xOf "${deb}" 'data.tar.*' | bsdtar -xf - -C "${scratch}"

	# The payload is already laid out as usr/{bin,share/applications,share/icons},
	# which is what pacman expects, so it is copied as-is.
	cp -a "${scratch}/." "${pkgdir}/"
}
