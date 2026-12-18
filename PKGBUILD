# Maintainer: agony <27015 at riseup dot net>

pkgname=whodb-cli-bin
pkgver=0.144.0
_cli=whodb-cli
pkgrel=1
pkgdesc='Database management CLI with a TUI and an MCP server (prebuilt)'
arch=('x86_64' 'aarch64' 'armv7h')
url='https://github.com/clidey/whodb'
license=('Apache-2.0')
depends=('glibc')
depends_x86_64=('libgcc' 'libstdc++')
depends_aarch64=('libgcc' 'libstdc++')
provides=("whodb-cli=${pkgver}")
conflicts=('whodb-cli')
install=whodb-cli.install
_release="${url}/releases/download/${pkgver}"
source=("whodb-${pkgver}-NOTICE::https://raw.githubusercontent.com/clidey/whodb/${pkgver}/NOTICE")
source_x86_64=("${_cli}-${pkgver}-linux-amd64::${_release}/${_cli}-linux-amd64")
source_aarch64=("${_cli}-${pkgver}-linux-arm64::${_release}/${_cli}-linux-arm64")
source_armv7h=("${_cli}-${pkgver}-linux-armv7::${_release}/${_cli}-linux-armv7")
sha256sums=('37540f248340b95d3a57125a8c5bda9a5a5cd332ec747d0ca15e2d7b83c5f4c0')
sha256sums_x86_64=('bc9b8408123989fb44453bbb973604a8944361c8ced9dca710cee9e35df3b0fb')
sha256sums_aarch64=('79d1f9d504419549d0129a580730141a0e29a2d7ba20c9cf5db71bb06cfd566c')
sha256sums_armv7h=('924339b86709ad8575148d183ce5c3186a0c97efabedd12f7ec313b58950e58b')

package() {
  install -Dm755 "${_cli}-${pkgver}"-linux-* "${pkgdir}/usr/bin/whodb"
  install -Dm644 "whodb-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
