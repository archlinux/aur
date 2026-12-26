# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hark-bin
pkgver=0.1.11
pkgrel=1
pkgdesc="Light podcast player for RSS feeds with its own audio engine"
arch=('x86_64')
url="https://github.com/junaydirfan/hark"
license=('MIT OR Apache-2.0')
depends=('alsa-lib' 'glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE-MIT::https://raw.githubusercontent.com/junaydirfan/hark/8b315abcb514dfb9dc2b6dfb49b197a48c798fcb/LICENSE-MIT"
        "${pkgname}-${pkgver}-LICENSE-APACHE::https://raw.githubusercontent.com/junaydirfan/hark/8b315abcb514dfb9dc2b6dfb49b197a48c798fcb/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/hark-linux-x86_64.tar.gz")
sha256sums=('6514c0d1bfc0374d11baa1d33a3bef2a9088fe868b6c7d19fcaf7977c5ccbdd2'
            'c95bae1d1ce0235ecccd3560b772ec1efb97f348a79f0fbe0a634f0c2ccefe2c')
sha256sums_x86_64=('bae92ca6dbba395801a5e1d77c7cbf2520ea3844d9fbc5765e0642979653b152')

package() {
  install -Dm755 "hark" -t "${pkgdir}/usr/bin"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE-MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE-APACHE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
