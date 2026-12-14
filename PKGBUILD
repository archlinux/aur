# Maintainer: novica <nnovica@gmail.com>

pkgname=ry
pkgver=0.16.0 # renovate: datasource=github-releases depName=sims1253/ry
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

sha512sums=('e31ade71f18422c8940ff8eec0e7cf7d996fffeebbb5df9d52c4e5b6c007988cb79b9d61fb2105251006365c651605cda7787dcb96062d2308efa7f7d82b3c9b')
