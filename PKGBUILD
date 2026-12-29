# Maintainer: ungareable  <github.com.impurity223@passmail.com>
pkgname=vortex-linux-bin
pkgver=2.12.0
pkgrel=2
pkgdesc="Unofficial build of Vortex Mod Manager by Arkazzae with essential tweaks for Bethesda games"
arch=('x86_64')
url="https://github.com/Arkazzae/VortexLinux"
license=('GPL-3.0-only')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'cairo'
    'cups'
    'dotnet-runtime'
    'fontconfig'
    'gtk3'
    'libappindicator'
    'libdrm'
    'libnotify'
    'libsecret'
    'libx11'
    'libxcb'
    'libxcomposite'
    'libxdamage'
    'libxext'
    'libxfixes'
    'libxkbcommon'
    'libxrandr'
    'libxss'
    'mesa'
    'nss'
    'pango'
    'wine'
    'wine-mono'
    'xdg-utils'
)
optdepends=(
    'kde-cli-tools: native trash support on KDE Plasma'
    'pipewire: screen sharing under Wayland'
)
provides=('vortex-linux')
conflicts=('vortex-linux' 'vortex-linux-appimage')
install=vortex-linux-bin.install
options=('!strip' '!debug')

_pkgfile="vortex-linux-${pkgver}-x86_64.pkg.tar.zst"
source=("${_pkgfile}::${url}/releases/download/v${pkgver}-${pkgrel}/${_pkgfile}")
noextract=("${_pkgfile}")
sha256sums=('205a1636d060ea0ece497e9cd935ca949b2abd8d88ef5cc7bd38234c78267d4b')

package() {
    bsdtar -xf "${srcdir}/${_pkgfile}" -C "${pkgdir}" \
        --exclude='.PKGINFO' \
        --exclude='.BUILDINFO' \
        --exclude='.MTREE' \
        --exclude='.INSTALL'
}
