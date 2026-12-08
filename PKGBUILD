# Maintainer: FTS427 <FTS427@outlook.com>

pkgname=lip-bin
_pkgname=lip
pkgver=0.47.0
pkgrel=1
pkgdesc="A package manager for LeviLamina"
arch=('x86_64')
url="https://github.com/LiteLDev/lip"
license=('GPL-3.0-only')
conflicts=('lip-git')
options=(!strip)
optdepends=(
    'gnutls: Wine server support'
    'fontconfig: Wine server support'
)
source=(
    "${pkgname}-${pkgver}.tar.xz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x64.tar.xz"
)
sha256sums=('95a02c7257be83e756a1039176d3cca2d808961b64aeeb2d0bfb0c9d5bfa28a1')

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
}
