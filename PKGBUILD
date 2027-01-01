# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=sculta-bin
pkgver=0.6.0
pkgrel=2
pkgdesc="Pure-Rust headless 3D polyhedral modeling engine for AI agents - CLI and MCP server (static binaries)"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/sculta"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip' '!debug')

# The release tarballs are musl static-pie and already stripped: re-stripping them
# strips nothing but does stop them being byte-identical to the bytes upstream's
# .sha256 files describe.
_repo=wrong-nebula/sculta

source=("LICENSE-${pkgver}::${url}/raw/v${pkgver}/LICENSE")
sha256sums=('975e156b77c19283c36cc6ba576e31269ee5d3dcb79c3a8a2eb3aec6d9512675')

source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/${_repo}/releases/download/v${pkgver}/sculta-linux-x86_64-musl.tar.gz")
sha256sums_x86_64=('60230f20dfc6f1474a45084d6529aa972d3f99ad74d78e13446e5ce0f9fa7345')
sha256sums_aarch64=('2edbd316c7a6b708b5ac2cd50cb06b39f0a119665d3c587fabc2d779fdab9ecf')

source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/${_repo}/releases/download/v${pkgver}/sculta-linux-aarch64-musl.tar.gz")

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

package() {
    install -Dm755 sculta "${pkgdir}/usr/bin/sculta"
    install -Dm755 sculta-mcp "${pkgdir}/usr/bin/sculta-mcp"
    install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
