# Maintainer: Yassine CHERRADI <yassinec3592 at gmail dot com>

pkgname=microbit-udev
pkgver=1.0.1
pkgrel=1
pkgdesc="A udev rule that enables WebUSB/WebHID communication with the BBC micro:bit"
arch=('any')
url="https://gitlab.com/yassinec.org/microbit-udev"
license=('MIT')
source=("$pkgname-$pkgver.rules::$url/-/raw/v$pkgver/60-microbit.rules"
        "$pkgname-$pkgver.LICENSE::$url/-/raw/v$pkgver/LICENSE")
sha256sums=('663d822e872123cf50afe13a81c64e6b82634271e902636862b8b3b53eeaa31d'
            'dec9fc87d97523702198835b2b5905d3195bdbb85a480a912c5a0a7089b25e53')

package() {
    install -Dm644 "${srcdir}/${pkgname}-${pkgver}.rules" "${pkgdir}/usr/lib/udev/rules.d/60-microbit.rules"
    install -Dm644 "${srcdir}/${pkgname}-${pkgver}.LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
