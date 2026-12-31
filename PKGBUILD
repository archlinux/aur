# Maintainer: smigtech

_pkgname=sofka
pkgname=sofka-bin
pkgdesc="A Kubernetes TUI, reimagined in Rust (prebuilt binary)"
pkgver=0.44.1
pkgrel=1
arch=('x86_64' 'aarch64')
url="https://github.com/nklmilojevic/${_pkgname}"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
# Upstream ships the binary already stripped.
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
# Renovate updates each hash together with the tag in its trailing comment.
sha256sums_x86_64=('d23368c4f8086d547cf6419e4eb909dfeac15ad3f1a97a1a33864ca08acf307b') # v0.44.1
sha256sums_aarch64=('8ada1894d18e9f971d431641befbd312ffacc4c506638aad5d7e620d7f02d245') # v0.44.1

package() {
    install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" \
        LICENSE-MIT LICENSE-APACHE THIRD-PARTY-LICENSES.txt RUST-LICENSES.html
}
