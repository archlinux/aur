# Maintainer: John Mylchreest <jmylchreest@gmail.com>
pkgname=colophon
pkgver=0.0.54
pkgrel=1
pkgdesc='Markdown static site generator with themes and pluggable publishers'
arch=('x86_64' 'aarch64')
url="https://github.com/jmylchreest/colophon"
license=('Apache-2.0')
makedepends=('go' 'git')
conflicts=('colophon-bin')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/jmylchreest/colophon/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('dec58a5d64f7a8136ad93251e703cff44a25ece574ac77344eedb193306209dc')

build() {
    cd "${pkgname}-${pkgver}"
    export CGO_ENABLED=0
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    go build -ldflags "-s -w -X github.com/jmylchreest/colophon/internal/cli.version=v${pkgver}" -o colophon ./cmd/colophon
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 colophon "${pkgdir}/usr/bin/colophon"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
