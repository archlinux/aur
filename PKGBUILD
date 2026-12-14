# Maintainer: Hekzory (https://github.com/Hekzory/hid-atk/issues)
_pkgname=hid-atk
pkgname=${_pkgname}-dkms
pkgver=0.4.0
pkgrel=1
pkgdesc='Battery, voltage and wireless link reporting for ATK mice'
arch=('any')
url="https://github.com/Hekzory/${_pkgname}"
license=('GPL-2.0-only')
depends=('dkms')
optdepends=('upower: desktop battery status' 'lm_sensors: read voltage with sensors')
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('b66b82ee396e2c9196c4a53c1e58559b07a45925968f784cb1c2c22f4453be21')

check() {
    make -C "${_pkgname}-${pkgver}" test
}

package() {
    cd "${_pkgname}-${pkgver}"
    install -Dm644 -t "$pkgdir/usr/src/${_pkgname}-${pkgver}" \
        Makefile dkms.conf atk-protocol.h hid-atk.c
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CONTRIBUTING.md ACKNOWLEDGEMENTS.md
}
