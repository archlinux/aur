# Maintainer: agony <27015 at riseup dot net>

pkgname=hindsight-cli-bin
pkgver=1.3.1
pkgrel=1
pkgdesc='Command-line client for a semantic memory server for AI agents (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/vectorize-io/hindsight'
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
optdepends=('npm: launch the web control plane with hindsight ui')
provides=("hindsight-cli=${pkgver}")
conflicts=('hindsight-cli')
_release="${url}/releases/download/v${pkgver}"
source=("hindsight-${pkgver}-LICENSE::https://raw.githubusercontent.com/vectorize-io/hindsight/v${pkgver}/LICENSE")
source_x86_64=("hindsight-${pkgver}-linux-amd64::${_release}/hindsight-linux-amd64")
source_aarch64=("hindsight-${pkgver}-linux-arm64::${_release}/hindsight-linux-arm64")
sha256sums=('01fde0bedf83bdc185065d7af524a61690efe576a67f922eaff3a1280c17b63a')
sha256sums_x86_64=('f235006980c46794a808afc9a1f11bfb9c12b2bb1915370068ebb2972524d217')
sha256sums_aarch64=('c377681d84159e6ba415ef56016d5ce159c03ecdba8dd6ea8cd41cf8e342b394')

package() {
  install -Dm755 hindsight-"${pkgver}"-linux-* "${pkgdir}/usr/bin/hindsight"
  install -Dm644 "hindsight-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
