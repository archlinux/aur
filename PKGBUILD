# Maintainer: agony <27015 at riseup dot net>

pkgname=whodb-cli-bin
pkgver=0.142.0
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
sha256sums_x86_64=('b0509541cc75489e71584b90e8d546ef6b5c439a1e1fd9fe20d87ef707e1bc76')
sha256sums_aarch64=('88dbc58670b0f7a31a970215485b246ae44f084e6209893a2809997695901e72')
sha256sums_armv7h=('bce994a329d0142474e1efbd8e33186af663800288ec77f1324c76e37aea7004')

package() {
  install -Dm755 "${_cli}-${pkgver}"-linux-* "${pkgdir}/usr/bin/whodb"
  install -Dm644 "whodb-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
