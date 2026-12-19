# Maintainer: Hekzory (https://github.com/Hekzory/hid-atk/issues)
_pkgname=hid-atk
pkgname=${_pkgname}-dkms
pkgver=0.6.0
pkgrel=1
pkgdesc='Battery, voltage and wireless link reporting for ATK mice'
arch=('any')
url="https://github.com/Hekzory/${_pkgname}"
license=('GPL-2.0-only')
depends=('dkms')
optdepends=('upower: desktop battery status' 'lm_sensors: read voltage with sensors')
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6352c6912a6c529391e049a244f43f596f03c5e662f2b29ac8cdc98c70777641')

check() {
    make -C "${_pkgname}-${pkgver}" test
}

package() {
    cd "${_pkgname}-${pkgver}"
    install -Dm644 -t "$pkgdir/usr/src/${_pkgname}-${pkgver}" \
        Makefile dkms.conf atk-protocol.h atk-poll.h hid-atk.c
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CONTRIBUTING.md ACKNOWLEDGEMENTS.md
}
