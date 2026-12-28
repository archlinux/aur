# Maintainer: agony <27015 at riseup dot net>

pkgname=pqsniff-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Passive TLS, QUIC and SSH handshake logger that shows post-quantum key exchange (prebuilt)'
arch=('x86_64' 'aarch64' 'armv7h' 'armv6h')
url='https://github.com/xydac/pqsniff'
license=('MIT')
provides=("pqsniff=${pkgver}")
conflicts=('pqsniff')
_release="${url}/releases/download/v${pkgver}"
_raw="https://raw.githubusercontent.com/xydac/pqsniff/v${pkgver}"
source=("pqsniff-${pkgver}-LICENSE::${_raw}/LICENSE"
        "pqsniff-${pkgver}.service::${_raw}/contrib/systemd/pqsniff.service")
source_x86_64=("pqsniff-${pkgver}-x86_64::${_release}/pqsniff-x86_64-unknown-linux-musl")
source_aarch64=("pqsniff-${pkgver}-aarch64::${_release}/pqsniff-aarch64-unknown-linux-musl")
source_armv7h=("pqsniff-${pkgver}-armv7h::${_release}/pqsniff-armv7-unknown-linux-musleabihf")
source_armv6h=("pqsniff-${pkgver}-armv6h::${_release}/pqsniff-arm-unknown-linux-musleabihf")
sha256sums=('ee2c6f19d2a940b46c4a0c59f712dc9f3979598427a665520962cbadbb9d74d9'
            'abe69a91d623f26f77363c1365d9636202f26e8b31203538db6e26008fdb5b15')
sha256sums_x86_64=('1e0ca065ed187215536b6ed0510798cb51c6f7dfc73ca62d2f962361769eeaa1')
sha256sums_aarch64=('81b0aa890f9d88f158606c11d48b0bd83f5e02b76386909f7d8023717f75c58f')
sha256sums_armv7h=('ce18759808a9e924dc050678d5974b00c60bad368445007497f94ca91170de76')
sha256sums_armv6h=('c4fd08fbb565fe66b14e5fe96c4c1332479872ce0029f236856a159bdcf696ab')

package() {
  install -Dm755 "pqsniff-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/pqsniff"
  sed 's|/usr/local/bin/pqsniff|/usr/bin/pqsniff|' "pqsniff-${pkgver}.service" > pqsniff.service
  install -Dm644 pqsniff.service -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 "pqsniff-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
