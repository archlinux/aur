# Maintainer: czyt <czytcn@gmail.com>

pkgname=tailremote-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Pure-C11 remote desktop host for Hyprland, Omarchy & Wayland over Tailscale"
arch=('x86_64')
url="https://github.com/LewisOrton/tailremote"
license=('AGPL-3.0-only')
depends=('wayland' 'libpipewire' 'wl-clipboard' 'curl')
optdepends=(
    'hyprland: Wayland desktop capture and input integration'
    'libnotify: desktop notifications via notify-send'
    'waybar: Omarchy status bar module'
    'tailscale: Tailnet HTTPS access'
    'ufw: automatic tailscale0 firewall rule on install'
)
provides=('tailremote')
conflicts=('tailremote')
install=tailremote-bin.install
options=('!strip' '!debug')

# Upstream publishes a ready Arch package for x86_64. There is no aarch64
# Arch asset in the release, so this package does not claim that architecture.
_pkgfile="tailremote-${pkgver}-1-x86_64.pkg.tar.zst"
source_x86_64=("${_pkgfile}::https://github.com/LewisOrton/tailremote/releases/download/v${pkgver}/${_pkgfile}")
noextract=("${_pkgfile}")
sha256sums_x86_64=('ec299ffbee0c7627df23f79fa1be80dbe51a3eef1df4b14bf340ceb7bc5588f9')

package() {
    # The release asset is an Arch package already; take its payload and
    # discard its metadata so makepkg builds this package's own.
    bsdtar --no-same-owner -xf "${srcdir}/${_pkgfile}" -C "${pkgdir}" \
        --exclude='.PKGINFO' \
        --exclude='.BUILDINFO' \
        --exclude='.MTREE' \
        --exclude='.INSTALL'

    # The shipped package uses a symlink into the licenses package. This
    # package declares the common SPDX identifier, so no copied text is needed.
    rm -rf "${pkgdir}/usr/share/licenses"
}
