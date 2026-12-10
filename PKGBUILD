# Maintainer: ray-powered <xinyuwei1024@gmail.com>

pkgname=ur22c-ucm
pkgver=0.1.0
pkgrel=1
pkgdesc="ALSA UCM2 VID:PID drop-in configuration for Steinberg UR22C USB Configuration 2"
arch=('any')
url="https://github.com/ray-powered/ur22c-ucm"
license=('BSD-3-Clause')
depends=('alsa-ucm-conf')
optdepends=(
    'ur22c-dkms: patched snd-usb-audio kernel module for USB Configuration 2'
    'ur22c-control: terminal mixer, DSP editor, and udev rule for USB Configuration 2'
)
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('9a599fba0172472c678e922bf5302136d6c5b781ca3073457e2a883fe2a605c0')

package() {
    cd "${pkgname}-${pkgver}"

    DESTDIR="${pkgdir}" ./install.sh

    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
