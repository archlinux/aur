# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=sculta-bin
pkgver=0.4.6
pkgrel=1
pkgdesc="Pure-Rust headless 3D polyhedral modeling engine for AI agents - CLI (static binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/sculta"
license=('GPL-3.0-or-later')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip' '!debug')

# The project was named Forma until after the v0.4.6 tag, so this release's assets
# and the binary inside them still carry that name while the project is Sculta.
# The binary is installed as `sculta` to match the current name; the asset URLs
# become sculta-linux-*-musl.tar.gz from the first post-rename release.
#
# Upstream publishes no MCP server binary, so sculta-mcp is only available from the
# source-built sculta package. The binary is musl static-pie and already stripped:
# re-stripping it strips nothing but does stop it being byte-identical to the
# bytes upstream's checksums describe.
_repo=wrong-nebula/sculta

source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/${_repo}/releases/download/v${pkgver}/forma-linux-x86_64-musl.tar.gz")
sha256sums_x86_64=('28716daf052b2cbb61773b75af420fb7f5ccf04e3617fb230baa583d2966fcd4')

source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/${_repo}/releases/download/v${pkgver}/forma-linux-aarch64-musl.tar.gz")
sha256sums_aarch64=('834b47f404d839d8c5e87c5c0948fba8868d5cf6e2d9c7588976b7ae2a8a8e51')

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

package() {
    install -Dm755 forma "${pkgdir}/usr/bin/${pkgname%-bin}"
}
