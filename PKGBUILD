pkgname=lddtree
pkgver=0.6.0
pkgrel=1
pkgdesc='Read the dynamic library dependency tree'
arch=('x86_64' 'i686' 'aarch64')
_repo='lddtree-rs'
url="https://github.com/messense/${_repo}"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')

_snapshot="${_repo}-${pkgver}"
source=("${url}/archive/v${pkgver}/${_snapshot}.tar.gz")
sha256sums=('9b74eac30f7c2a8ab82ab63ea00b51fbfb71627cef4c0ef9143e7980cd1be1ef')

prepare() {
    cd "${_snapshot}"
    cargo fetch --locked --target host-tuple
}

build() {
    cd "${_snapshot}"
    cargo build --frozen --release --target-dir "${srcdir}"
}

check() {
    cd "${_snapshot}"
    cargo test --frozen
}

package() {
    install -Dm755 "release/${pkgname}" -t "${pkgdir}/usr/bin"
    install -Dm644 "${_snapshot}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
