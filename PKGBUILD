# Maintainer: John Mylchreest <jmylchreest@gmail.com>
pkgname=colophon
pkgver=0.0.51
pkgrel=1
pkgdesc="Themed Markdown static-site generator with pluggable publishers"
arch=('x86_64' 'aarch64')
url="https://github.com/jmylchreest/colophon"
license=('Apache-2.0')
makedepends=('go' 'git')
conflicts=('colophon-bin')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/jmylchreest/colophon/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('bb808a10cd3661ed302e59f20f97e30caa8c8fd977bcb024b3ca9ef7980c5058')

build() {
    cd "${pkgname}-${pkgver}"
    export CGO_ENABLED=0
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    # go.work (shipped in the tarball) builds the bundled ./search submodule from source.
    go build -ldflags "-s -w -X github.com/jmylchreest/colophon/internal/cli.version=v${pkgver}" -o colophon ./cmd/colophon
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 colophon "${pkgdir}/usr/bin/colophon"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
