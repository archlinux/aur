pkgname=openvector
# renovate: datasource=github-releases depName=Microck/openvector
pkgver=0.3.1
pkgrel=1
pkgdesc="Raster-to-vector converter CLI: traces PNG, JPEG, GIF, BMP and TIFF into SVG, PDF, EPS, AI, DXF and EMF"
arch=('x86_64' 'aarch64')
url="https://github.com/Microck/openvector"
license=('AGPL-3.0-only')
depends=('gcc-libs')
provides=('openvector')
# smoke-test: openvector --help
makedepends=('cargo' 'git' 'python')
options=(!lto !debug)
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('74af85f67eeee46210875280c097c3bde24f66daa970daac9b775f57ff3c3cb4')

build() {
    cd "$pkgname/rust"
    export CARGO_TARGET_DIR=target
    cargo build --release --locked -p openvector-cli
}

package() {
    cd "$pkgname"
    install -Dm755 rust/target/release/openvector -t "$pkgdir/usr/bin"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
