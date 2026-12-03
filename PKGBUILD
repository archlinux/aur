# Maintainer: agony <27015 at riseup dot net>

pkgname=helix-db-bin
pkgver=3.9.0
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
sha256sums_x86_64=('a5781cdfb6aadf2fa565c9e3a11030f8920c3437c9ecf37014e362b68aca809c')
sha256sums_aarch64=('ec2b49bfadff312604843998d9f670b5b52bf9cca32b5a4cc72276bf73b6b3b5')

package() {
  install -Dm755 helix-"${pkgver}"-*-unknown-linux-gnu "${pkgdir}/usr/bin/helix-db"
}
