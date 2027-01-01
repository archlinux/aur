# Maintainer: Keyaruga <keyaruga333@gmail.com>
# Co-Maintainer: Mohammadreza Abdollahzadeh Mashizi <morealaz at gmail dot com>

pkgname=aether-proxy-bin
pkgver=2.5.0
pkgrel=1
pkgdesc="User-space proxy client with a local SOCKS5 listener and systemd service"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/CluvexStudio/Aether"
license=('AGPL-3.0-only')
depends=('gcc-libs')
conflicts=('aether-proxy')
backup=('etc/aether/aether.env')

source=(
    'aether.service'
    'aether.sysusers'
    'aether.env'
)
source_x86_64=(
    "aether-linux-x86_64.tar.gz::https://github.com/CluvexStudio/Aether/releases/download/v${pkgver}/aether-linux-x86_64.tar.gz"
)
source_aarch64=(
    "aether-linux-arm64.tar.gz::https://github.com/CluvexStudio/Aether/releases/download/v${pkgver}/aether-linux-arm64.tar.gz"
)
source_armv7h=(
    "aether-linux-armv7.tar.gz::https://github.com/CluvexStudio/Aether/releases/download/v${pkgver}/aether-linux-armv7.tar.gz"
)

sha256sums=(
    'f33b962666744134d9135fca4a6094e0c0b01defd4bb0a61268a8973c98849a9'
    '7d1f44f479489394d6ad364e6fd946ca608d9560777b8dbe20ead12d1fe09d2a'
    '024cd6243bc735b15d44c5f5285da0a8b4d590250048ac4e08740efa72b55c64'
)
sha256sums_x86_64=('9568f2a608bc8807edd8e9730199905748b45cf4751d460570fa99045db74ca3')
sha256sums_aarch64=('5ec83bc752b77d5413e6699ec1e4b734d6ceeded238be911a2dbd08f314cb679')
sha256sums_armv7h=('4145bca3e4d439b8698f6055cabb43f60d44006fb9c3ee90f5068bd641075bb6')

package() {
    install -Dm755 "${srcdir}/aether" "${pkgdir}/usr/lib/aether/aether"
    install -d "${pkgdir}/usr/lib/aether/pt"
    cp -a "${srcdir}/pt/." "${pkgdir}/usr/lib/aether/pt/"

    install -Dm644 "${srcdir}/aether.service" "${pkgdir}/usr/lib/systemd/system/aether.service"
    install -Dm644 "${srcdir}/aether.sysusers" "${pkgdir}/usr/lib/sysusers.d/aether.conf"
    install -Dm644 "${srcdir}/aether.env" "${pkgdir}/etc/aether/aether.env"

    install -d "${pkgdir}/usr/bin"
    ln -s /usr/lib/aether/aether "${pkgdir}/usr/bin/aether"

    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    cp -a "${srcdir}/LICENSES/." "${pkgdir}/usr/share/licenses/${pkgname}/"
}
