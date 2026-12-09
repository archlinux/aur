# Maintainer: agony <27015 at riseup dot net>

pkgname=helix-db-bin
pkgver=3.10.0
pkgrel=1
pkgdesc='CLI for an OLTP graph database with vector and full-text search (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/HelixDB/helix-db'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
optdepends=('docker: run local instances'
            'npm: TypeScript queries and agent skill installs'
            'podman: run local instances')
provides=("helix-db=${pkgver}")
conflicts=('helix-db')
install=helix-db.install
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("helix-${pkgver}-x86_64-unknown-linux-gnu::${_release}/helix-x86_64-unknown-linux-gnu")
source_aarch64=("helix-${pkgver}-aarch64-unknown-linux-gnu::${_release}/helix-aarch64-unknown-linux-gnu")
sha256sums_x86_64=('342656f0fc4bdbe0b6a3a535668b80c6462e299e8a37bbef4e151ca5ebf34756')
sha256sums_aarch64=('9ff25a49d4a7db08e31e2e4b5dd0799249d6b7c0b345c491c842d9734589c6a4')

package() {
  install -Dm755 helix-"${pkgver}"-*-unknown-linux-gnu "${pkgdir}/usr/bin/helix-db"
}
