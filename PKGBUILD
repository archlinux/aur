# Maintainer: Youknow-sys <samani0019 at gmail dot com>

pkgname=dorion-bin
pkgver=7.1.0
_rpmrel=1
pkgrel=1
pkgdesc="Tiny alternative Discord client with a smaller footprint, snappier startup, themes, plugins and more!"
arch=('x86_64') # no aarch64: extra/cef is x86_64-only
url="https://github.com/SpikeHD/Dorion"
license=('GPL-3.0-only')
depends=(
    'cef'
    'gtk3'
    'hicolor-icon-theme'
    'libayatana-appindicator'
    'libxcb'
    'openssl'
    'xdg-utils'
)
optdepends=(
    'xdg-desktop-portal: system accent color and idle detection'
)
provides=('dorion')
conflicts=('dorion')
options=('!debug' '!strip')

source_x86_64=("${pkgname}-${pkgver}-x86_64.rpm::${url}/releases/download/v${pkgver}/Dorion_${pkgver}-${_rpmrel}.x86_64.rpm")
# aarch64 needs cef, which is x86_64-only in the repos
#source_aarch64=("${pkgname}-${pkgver}-aarch64.rpm::${url}/releases/download/v${pkgver}/Dorion_${pkgver}-${_rpmrel}.aarch64.rpm")

sha256sums_x86_64=('3c1c10435489e1d77d660a9335af44aef4a2a696047c70e2735e2277e060b607')
#sha256sums_aarch64=('d40eec6d5972145af9f5dba87c3ff6f49d56c8bb00ebbea198fd3f0c2706848a')

package() {
    cp -dr --no-preserve=ownership "${srcdir}/usr" "${pkgdir}/"
    ln -s Dorion "${pkgdir}/usr/bin/dorion"
}
