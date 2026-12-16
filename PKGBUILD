# Maintainer: czyt <czytcn@gmail.com>
pkgname=hatoba-bin
pkgver=0.8.10
pkgrel=1
pkgdesc="Open-source desktop SSH client with an AI assistant and end-to-end encrypted sync through your own Cloudflare account"
arch=('x86_64')
url="https://hatoba.fog.moe"
license=('MIT')
depends=(
    'webkit2gtk-4.1'
    'gtk3'
    'libayatana-appindicator'
    'libsecret'
    'openssl'
)
optdepends=('gnome-keyring: keep sync credentials in a Secret Service keyring (org.freedesktop.secrets)')
provides=('hatoba')
conflicts=('hatoba')
options=('!strip' '!debug')
source_x86_64=("Hatoba_${pkgver}_linux-x64.deb::https://github.com/scarletkc/Hatoba/releases/download/v${pkgver}/Hatoba_${pkgver}_linux-x64.deb")
sha256sums_x86_64=('c9e6a0ed9b61c5207afe3a5f8b456e65c89148619e97b7ca9de739cdc57075c3')

package() {
    local _deb="Hatoba_${pkgver}_linux-x64.deb"

    # Dynamically select the data archive member in case deb compression changes
    local _data_member
    _data_member=$(ar t "${srcdir}/${_deb}" | awk '/^data\.tar\.(gz|xz|zst|bz2|lzma)$/ { print; exit }')
    [[ -n "${_data_member}" ]] || { echo "deb has no supported data archive" >&2; return 1; }

    ar p "${srcdir}/${_deb}" "${_data_member}" |
        bsdtar --no-same-owner -xf - -C "${pkgdir}"

    chmod -R u=rwX,go=rX "${pkgdir}"

    # Marker that makes Hatoba leave updates to pacman instead of running its
    # own updater (which would call dpkg).
    install -dm755 "${pkgdir}/usr/lib/Hatoba"
    printf 'aur\n' > "${pkgdir}/usr/lib/Hatoba/managed-by-package-manager"
}
