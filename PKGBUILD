# Maintainer: Hekzory (https://github.com/Hekzory/hid-atk/issues)
_pkgname=hid-atk
pkgname=${_pkgname}-dkms
pkgver=0.1.0
pkgrel=1
pkgdesc='Battery, voltage and wireless link reporting for ATK mice'
arch=('any')
url="https://github.com/Hekzory/${_pkgname}"
license=('GPL-2.0-only')
depends=('dkms')
optdepends=('upower: desktop battery status' 'lm_sensors: read voltage with sensors')
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1d55b524685c378ce7d0e14007780942313f9cca90eda6842db2fb238eb1732b')

check() {
    make -C "${_pkgname}-${pkgver}" test
}

package() {
    cd "${_pkgname}-${pkgver}"
    install -Dm644 -t "$pkgdir/usr/src/${_pkgname}-${pkgver}" \
        Makefile dkms.conf atk-protocol.h hid-atk.c
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CONTRIBUTING.md
}
