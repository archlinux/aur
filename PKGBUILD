# Maintainer: agony <27015 at riseup dot net>

pkgname=hindsight-cli-bin
pkgver=1.3.3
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
sha256sums_x86_64=('d9e49ab41f7bdaa9e3bcd376061fb4ac84e68b20f4eec145617fd79c9d8cf1c5')
sha256sums_aarch64=('fec7351d513b616d665bd0d91b7b700de8ec60e83ed977a6b2292b22b38e8e3a')

package() {
  install -Dm755 hindsight-"${pkgver}"-linux-* "${pkgdir}/usr/bin/hindsight"
  install -Dm644 "hindsight-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
