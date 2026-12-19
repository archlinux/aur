# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=trill-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Spotify client with synced lyrics and an equalizer (needs Spotify Premium)"
arch=('x86_64')
url="https://github.com/junaydirfan/trill"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'libpulse' 'openssl-3' 'xdg-utils')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/junaydirfan/trill/v${pkgver}/LICENSE-MIT"
        "${pkgname}-${pkgver}-LICENSE-APACHE::https://raw.githubusercontent.com/junaydirfan/trill/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/trill-linux-x86_64.tar.gz")
sha256sums=('6514c0d1bfc0374d11baa1d33a3bef2a9088fe868b6c7d19fcaf7977c5ccbdd2'
            'c95bae1d1ce0235ecccd3560b772ec1efb97f348a79f0fbe0a634f0c2ccefe2c')
sha256sums_x86_64=('dbf4fb9c503fbf322a741187fe17a0ef85a8f1e8dc0971787c6058299e8274d0')

package() {
  install -Dm755 "trill" -t "${pkgdir}/usr/bin"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
