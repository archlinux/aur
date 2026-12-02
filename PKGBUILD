# Maintainer: novica <nnovica@gmail.com>

pkgname=ry-bin
pkgver=0.13.0 # renovate: datasource=github-releases depName=sims1253/ry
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
sha256sums_x86_64=('fadced12e83686287dc611d60d7b22570cf6d8b798179a29fc0780de1b254e76')
sha256sums_aarch64=('c17fada010e77445f822e5c177c11c49b6508e60fb4d59e37d0aba54d7b50922')
