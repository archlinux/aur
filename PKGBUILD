# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=sculta-bin
pkgver=0.5.0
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
sha256sums_x86_64=('376e6c287dc23b3622499f3f01a407b3445799592fa677d11553ae0c3d2674bc')
sha256sums_aarch64=('84f00e71c540e85e70bd62a43b7e379c7b5beed4e9ff9d07208023f65012f8c4')

source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/${_repo}/releases/download/v${pkgver}/sculta-linux-aarch64-musl.tar.gz")

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

package() {
    install -Dm755 sculta "${pkgdir}/usr/bin/sculta"
    install -Dm755 sculta-mcp "${pkgdir}/usr/bin/sculta-mcp"
}
