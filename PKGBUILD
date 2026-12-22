# Maintainer: agony <27015 at riseup dot net>

pkgname=hindsight-cli-bin
pkgver=1.4.1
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
sha256sums_x86_64=('e89771b0786a8a2e6c2b73fc5bcd51718a27af99c6e1498c337c609c987f2992')
sha256sums_aarch64=('b23e1cd06b89892e0ed4565da2d2a3d84a5b2ec884910744125743cce73bcde0')

package() {
  install -Dm755 hindsight-"${pkgver}"-linux-* "${pkgdir}/usr/bin/hindsight"
  install -Dm644 "hindsight-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
