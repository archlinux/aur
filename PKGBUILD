# Maintainer: agony <27015 at riseup dot net>

pkgname=helix-db-bin
pkgver=3.10.1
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
sha256sums_x86_64=('65a38e3b132dd400b2520cf64b1cbcf01bb2e9583502bf7785de3b49f151f096')
sha256sums_aarch64=('a5ecffc9984d92c7db70ddc0f535f1231d3edfa9608d0afff6f7ab465c102afa')

package() {
  install -Dm755 helix-"${pkgver}"-*-unknown-linux-gnu "${pkgdir}/usr/bin/helix-db"
}
