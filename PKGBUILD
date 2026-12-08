# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=hullyeah-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Pure-Rust headless 3D mesh conditioner, CLI and MCP server for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/wrong-nebula/hullyeah"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc')
provides=('hullyeah')
conflicts=('hullyeah')
options=('!strip' '!debug')
source_x86_64=("hullyeah-${pkgver}-linux-x86_64.tar.gz::${url}/releases/download/v${pkgver}/hullyeah-v${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('772c232a56312ce4855d66f5ea34df7d39a2e8681815933a3aedc187dc7eaf94')
source_aarch64=("hullyeah-${pkgver}-linux-aarch64.tar.gz::${url}/releases/download/v${pkgver}/hullyeah-v${pkgver}-linux-aarch64.tar.gz")
sha256sums_aarch64=('f5277108eab7f5d8ec803932b64d19d17424fe23bad22a03fa9e80af980ff6e1')

_repo=wrong-nebula/hullyeah

latestver() {
    gh api "repos/${_repo}/releases/latest" --jq '.tag_name' | sed -E 's/^v//'
}

# Upstream strips both binaries before archiving them, and the release's SHA256SUMS
# describes exactly those bytes, so stripping again would break the one property a
# prebuilt package exists to keep.
package() {
    local dir="hullyeah-v${pkgver}-linux-${CARCH}"
    install -Dm755 "${dir}/hullyeah" "${pkgdir}/usr/bin/hullyeah"
    install -Dm755 "${dir}/hullyeah-mcp" "${pkgdir}/usr/bin/hullyeah-mcp"
    install -Dm644 "${dir}/LICENSE" "${pkgdir}/usr/share/licenses/hullyeah-bin/LICENSE"
}
