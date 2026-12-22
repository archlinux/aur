# Maintainer: czyt <czytcn@gmail.com>

pkgname=tailremote-bin
pkgver=2.4.0
pkgrel=2
pkgdesc="Pure-C11 remote desktop host for Hyprland, Omarchy & Wayland over Tailscale"
arch=('x86_64')
url="https://github.com/LewisOrton/tailremote"
license=('AGPL-3.0-only')
depends=('wayland' 'libpipewire' 'libei' 'wl-clipboard' 'curl' 'openssl')
optdepends=(
    'hyprland: Wayland desktop capture and input integration'
    'libnotify: desktop notifications via notify-send'
    'waybar: Omarchy status bar module'
    'tailscale: Tailnet HTTPS access'
    'x264: software H.264 encoder fallback'
    'ufw: automatic tailscale0 firewall rule on install'
)
provides=('tailremote')
conflicts=('tailremote')
install=tailremote-bin.install
options=('!strip' '!debug')

# Upstream publishes a ready Arch package for x86_64. There is no aarch64
# Arch asset in the release, so this package does not claim that architecture.
# Newer releases use an unversioned asset name inside the versioned tag URL.
_pkgfile="tailremote-x86_64.pkg.tar.zst"
_source="${pkgname}-${pkgver}-x86_64.pkg.tar.zst"
source_x86_64=("${_source}::https://github.com/LewisOrton/tailremote/releases/download/v${pkgver}/${_pkgfile}")
noextract=("${_source}")
sha256sums_x86_64=('5ced337cd052c819bdeefd12664bc13cad2bb35e359671ba70739905372afb51')

package() {
    # The release asset is an Arch package already; take its payload and
    # discard its metadata so makepkg builds this package's own.
    bsdtar --no-same-owner -xf "${srcdir}/${_source}" -C "${pkgdir}" \
        --exclude='.PKGINFO' \
        --exclude='.BUILDINFO' \
        --exclude='.MTREE' \
        --exclude='.INSTALL'

    # The shipped package uses a symlink into the licenses package. This
    # package declares the common SPDX identifier, so no copied text is needed.
    rm -rf "${pkgdir}/usr/share/licenses"
}
