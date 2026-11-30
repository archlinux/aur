# Maintainer: agony <27015 at riseup dot net>

pkgname=helix-db-bin
pkgver=3.8.0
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
sha256sums_x86_64=('a8cb03991b9da35efcab363c7b33f3ccd3c8b878a2b6a895dec5254a63f634bf')
sha256sums_aarch64=('6aed2946e604dfb0862ac4e9a0b556ddebb6e968b8706d8a68627ac28a6bb562')

package() {
  install -Dm755 helix-"${pkgver}"-*-unknown-linux-gnu "${pkgdir}/usr/bin/helix-db"
}
