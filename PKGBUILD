# Maintainer: novica <nnovica@gmail.com>

pkgname=ry-bin
pkgver=0.17.0 # renovate: datasource=github-releases depName=sims1253/ry
pkgrel=1
pkgdesc="A fast static checker for the R language, written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/sims1253/ry"
license=('MIT')
depends=('glibc' 'libgcc')
conflicts=('ry')
options=('!debug')
provides_x86_64=("ry=${pkgver}")
provides_aarch64=("ry=${pkgver}")
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/sims1253/ry/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/sims1253/ry/releases/download/v${pkgver}/ry-cli-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/sims1253/ry/releases/download/v${pkgver}/ry-cli-aarch64-unknown-linux-gnu.tar.gz")

package() {
    cd "$srcdir"

    install -Dm755 "ry-cli-${CARCH}-unknown-linux-gnu/ry" "$pkgdir/usr/bin/ry"
    install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha256sums=('353fb9a55ca9189ff5f2b6a5a1484c38fa2e7dde5494a21de8361f6fe2cf9cbe')
sha256sums_x86_64=('581aafaf61240e7a79735f4d85bdf86f9f7c7eb4f5903bd70a15cf03886fe9df')
sha256sums_aarch64=('0c8b258653f5f685a50a9b525bba4848f61c8871b79a972e482805f6d649d476')
