# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=sculta-bin
pkgver=0.5.1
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
sha256sums_x86_64=('21dab1a66b001a521b266c1b82877d50501f5e684f0ff15185d5ae989104d10d')
sha256sums_aarch64=('0e2cc8826fbde80d574904ae45d0b5c75a0caa07cf60f386275ad9edf77e4a6f')

source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/${_repo}/releases/download/v${pkgver}/sculta-linux-aarch64-musl.tar.gz")

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

package() {
    install -Dm755 sculta "${pkgdir}/usr/bin/sculta"
    install -Dm755 sculta-mcp "${pkgdir}/usr/bin/sculta-mcp"
}
