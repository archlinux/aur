# Maintainer: novica <nnovica@gmail.com>

pkgname=ry
pkgver=0.15.1 # renovate: datasource=github-releases depName=sims1253/ry
pkgrel=1
pkgdesc="A fast static checker for the R language, written in Rust"
url="https://github.com/sims1253/ry"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=(
    libgcc
    glibc
)
conflicts=('ry-bin')
optdepends=()
makedepends=('rust' 'git')
options=('!lto' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/sims1253/ry/archive/v${pkgver}.tar.gz")

prepare() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    cargo fetch --locked
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  cargo build --release --locked -p ry-cli
}

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}/target/release/ry"  "${pkgdir}/usr/bin/ry"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha512sums=('d79ff0b16e036c3ccbf81c17c47eaf6685c3d3ea48489341dab9b2ef9142109e018640c172a4c6ea96231988448b70133481ee44eebaa097b128284eb15d824d')
