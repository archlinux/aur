# Maintainer: novica <nnovica@gmail.com>

pkgname=ry
pkgver=0.13.0 # renovate: datasource=github-releases depName=sims1253/ry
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

sha512sums=('3178b3de5f3aff7546904d2a9ec9a5c72d6d856d03130e328dce3d9d358c070df0b2c4a5dabc4f20d633e2efaeca8c0f64a271a6769f4dfa6d5bf49dbaff8f3f')
