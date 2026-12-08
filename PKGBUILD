# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=clipen-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Pure-Rust headless 2D NURBS, SVG and .ai vector CAD engine, CLI and MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/clipen"
license=('MIT' 'Apache-2.0')
depends=()
provides=('clipen')
conflicts=('clipen')
options=('!strip' '!debug')
source_x86_64=("clipen-${pkgver}-linux-x86_64-musl.tar.gz::${url}/releases/download/v${pkgver}/clipen-linux-x86_64-musl.tar.gz"
               "clipen-LICENSE-MIT::${url}/raw/v${pkgver}/LICENSE-MIT")
sha256sums_x86_64=('db6864b8a6d522de1b142918a99ecf3ff94fedf2669e8523538e1358ebd7b0b5'
                   'd00215658cde5d6c81af811453424f93cf04c60c7233cb82440c522cf1f04337')
source_aarch64=("clipen-${pkgver}-linux-aarch64-musl.tar.gz::${url}/releases/download/v${pkgver}/clipen-linux-aarch64-musl.tar.gz"
                "clipen-LICENSE-MIT::${url}/raw/v${pkgver}/LICENSE-MIT")
sha256sums_aarch64=('3044f86a57725c3b7f4ed2e00c2e0fcf81fd2e4b86565f2c8f4a82a557b51080'
                    'd00215658cde5d6c81af811453424f93cf04c60c7233cb82440c522cf1f04337')

_repo=wrong-nebula/clipen

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

# The release tarball carries the binary alone, so the MIT text (Arch treats MIT as a
# custom licence that must ship its copyright line) comes from the same version tag.
#
# The binary is a static-pie musl build with no NEEDED entries, hence no dependencies,
# and upstream strips it before archiving, so stripping again would only rewrite the
# ELF container.
package() {
    install -Dm755 clipen "${pkgdir}/usr/bin/clipen"
    install -Dm644 clipen-LICENSE-MIT "${pkgdir}/usr/share/licenses/clipen-bin/LICENSE-MIT"
}
