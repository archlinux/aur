# Maintainer: darkmagicsauce <caitlyn dot williams at proton dot me>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

_pkgname=rpak
pkgname=${_pkgname}-bin
pkgver=0.5.2
pkgrel=1
pkgdesc="flatpak wrapper with parallel extra-data downloads and cleanup"
arch=('x86_64' 'aarch64')
url="https://github.com/flatpark/rpak"
license=('MIT')
depends=('flatpak')
provides=("${_pkgname}=${pkgver}")
conflicts=(${_pkgname})

source=("LICENSE::${url}/raw/refs/tags/v${pkgver}/LICENSE")

sha256sums=('5f573f55fca363d825b4dea06e75710d51a3dc6ca0237ecc2982ceb11b8db972')

source_x86_64=("${_pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/rpak-linux-x86_64")
source_aarch64=("${_pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/rpak-linux-aarch64")

sha256sums_x86_64=('bd64ab4a82271483bc5adba8c077e85b9578bbe8710d2707c468e772e254fb41')
sha256sums_aarch64=('012ca404f2d77f08c6eafaa80cbe2a1dca7c6627f2806eaf229c19bfb5e521b3')

package() {
	install -Dm775 "${srcdir}/${_pkgname}-${pkgver}" "${pkgdir}/usr/bin/rpak"
	install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
