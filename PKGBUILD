# Maintainer: alchitry <support@alchitry.com>
# Contributor: r1cebank <rbnk@elica.io>

pkgname=alchitry-labs-nightly-bin
_pkgname=alchitry-labs-nightly
pkgver=2.1.0.10
pkgrel=1
pkgdesc='Alchitry Labs - Write, build, and load projects for Alchitry FPGA development boards (Nightly Binary Release)'
arch=('x86_64')
license=('GPL-3.0-only')
url='https://github.com/alchitry/Alchitry-Labs-V2-Nightly'
provides=('alchitry-labs-nightly')
conflicts=('alchitry-labs-nightly')
depends=('glibc' 'gcc-libs' 'systemd-libs' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader')
options=('!strip')

source=("$pkgname-$pkgver.tar.gz::https://github.com/alchitry/Alchitry-Labs-V2-Nightly/releases/download/$pkgver/alchitry-labs-nightly-$pkgver-linux-amd64.tar.gz")
sha256sums=("d3a12fc9eb524c084a0e18cd8e70f0b497474ca34fa33ff257b569289f9dae64")

package() {
    local _appdir="/usr/lib/alchitry/${_pkgname}"
    mkdir -p "${pkgdir}/${_appdir}"
    mkdir -p "${pkgdir}/usr/share"
    mkdir -p "${pkgdir}/usr/bin"

    cd "$srcdir/$_pkgname-$pkgver"

    cp -a --no-preserve=ownership share/{applications,icons,metainfo,mime} "${pkgdir}/usr/share/"
    cp -a --no-preserve=ownership bin "${pkgdir}/${_appdir}/"
    install -Dm644 share/alchitry/99-alchitry.rules "${pkgdir}/usr/lib/udev/rules.d/99-alchitry-nightly.rules"

    ln -s "${_appdir}/bin/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    ln -s "${_appdir}/bin/alchitry" "${pkgdir}/usr/bin/alchitry-nightly"
}
