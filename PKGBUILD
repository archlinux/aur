# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=sculta-bin
pkgver=0.4.7
pkgrel=1
pkgdesc="Pure-Rust headless 3D polyhedral modeling engine for AI agents - CLI and MCP server (static binaries)"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/sculta"
license=('GPL-3.0-or-later')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip' '!debug')

# The release tarballs are musl static-pie and already stripped: re-stripping them
# strips nothing but does stop them being byte-identical to the bytes upstream's
# .sha256 files describe.
_repo=wrong-nebula/sculta

source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/${_repo}/releases/download/v${pkgver}/sculta-linux-x86_64-musl.tar.gz")
sha256sums_x86_64=('6372c368ff2fd2c5525d400ef1746ea8765617c0c0f701809933027d6d107f29')

source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/${_repo}/releases/download/v${pkgver}/sculta-linux-aarch64-musl.tar.gz")
sha256sums_aarch64=('214a9b47ebfdcca1d7e2f16b012c8f73300663c81f85b783384d12f1ae4e532d')

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

package() {
    install -Dm755 sculta "${pkgdir}/usr/bin/sculta"
    install -Dm755 sculta-mcp "${pkgdir}/usr/bin/sculta-mcp"
}
