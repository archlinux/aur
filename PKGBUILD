# Maintainer: agony <27015 at riseup dot net>

pkgname=hindsight-cli-bin
pkgver=1.3.0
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
sha256sums_x86_64=('fbfed21d5ed3072b3a5f8e667da604826e018cbb0acc92726abcc800f4fbbec7')
sha256sums_aarch64=('51b9d212a7c474e1cb7de03aa0edb5aade69510dbb58d5576d7ed026f2beeadd')

package() {
  install -Dm755 hindsight-"${pkgver}"-linux-* "${pkgdir}/usr/bin/hindsight"
  install -Dm644 "hindsight-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
