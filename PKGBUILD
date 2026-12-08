# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

_pkgname=hummingbird-player
pkgname=${_pkgname}-appimage
pkgver=0.4.1
pkgrel=1
pkgdesc='Modern music player written in Rust using GPUI with a focus on design and performance (prebuilt AppImage)'
arch=('x86_64' 'aarch64')
url='https://hummingbird.mailliw.org/'
license=('Apache-2.0')
depends=(
    'alsa-lib'
    'fuse3'
    'gcc-libs'
    'glibc'
    'hicolor-icon-theme'
    'libpipewire'
    'libxcb'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
)
makedepends=('7zip' 'minisign')
provides=("${_pkgname}=${pkgver}")
# AirVPN's unrelated `hummingbird` package also ships /usr/bin/hummingbird.
conflicts=("${_pkgname}" 'hummingbird')
options=('!strip' '!debug')

_appimage="hummingbird-${pkgver}-${CARCH}.AppImage"
_release_url="https://git.mailliw.org/hummingbird/hummingbird/releases/download/${pkgver}"
# Upstream minisign public key, from README.md ("Stable Builds").
_minisign_pubkey='RWTVGbNhJ/77g9Dm280SNcfxaPz118Hgg8vI55tFX83sIMiObZuxpDyV'

# Arch names are spelled out rather than using ${CARCH}: makepkg --printsrcinfo
# evaluates every source_<arch> array with the host's CARCH.
source_x86_64=(
    "hummingbird-${pkgver}-x86_64.AppImage::${_release_url}/hummingbird-x86_64.AppImage"
    "hummingbird-${pkgver}-x86_64.AppImage.minisig::${_release_url}/hummingbird-x86_64.AppImage.minisig"
)
source_aarch64=(
    "hummingbird-${pkgver}-aarch64.AppImage::${_release_url}/hummingbird-aarch64.AppImage"
    "hummingbird-${pkgver}-aarch64.AppImage.minisig::${_release_url}/hummingbird-aarch64.AppImage.minisig"
)
noextract=(
    "hummingbird-${pkgver}-x86_64.AppImage"
    "hummingbird-${pkgver}-aarch64.AppImage"
)

sha256sums_x86_64=('a34499e93cb97d030f1b2b27402f9855791758b3e195797415f175b1d92c02c9'
    'a08fe68d00f783833738365efafe72a550c97ed42468564d80820628d2b36a2f')
# TODO: upstream doesn't publish aarch64 assets yet; run updpkgsums once it does.
sha256sums_aarch64=(
    'SKIP'
    'SKIP'
)

prepare() {
    minisign -V -P "${_minisign_pubkey}" \
        -m "${_appimage}" -x "${_appimage}.minisig"

    # Extract metadata with 7z rather than executing the AppImage runtime.
    rm -rf squashfs-root
    7z x -osquashfs-root -y "${_appimage}" \
        usr/share/applications usr/share/icons >/dev/null
}

package() {
    install -Dm755 "${_appimage}" \
        "${pkgdir}/opt/${pkgname}/Hummingbird.AppImage"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s "/opt/${pkgname}/Hummingbird.AppImage" \
        "${pkgdir}/usr/bin/hummingbird"

    local desktop=squashfs-root/usr/share/applications/org.mailliw.hummingbird.desktop
    local icon=squashfs-root/usr/share/icons/hicolor/scalable/apps/org.mailliw.hummingbird.svg

    # Upstream desktop entry already uses Exec=hummingbird; pin it to the
    # wrapper symlink so it works regardless of PATH.
    sed -E 's|^Exec=.*|Exec=/usr/bin/hummingbird|' "${desktop}" |
        install -Dm644 /dev/stdin \
            "${pkgdir}/usr/share/applications/org.mailliw.hummingbird.desktop"

    install -Dm644 "${icon}" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/org.mailliw.hummingbird.svg"
}
