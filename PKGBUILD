# Maintainer: novica <nnovica@gmail.com>

pkgname=ir
pkgver=0.4.2 # renovate: datasource=github-releases depName=r-lib/ir
pkgrel=1
pkgdesc="Run standalone R scripts from embedded dependency metadata"
url="https://github.com/r-lib/ir"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=(
    libgcc
    glibc
)
conflicts=('ir-bin')
optdepends=()
makedepends=('rust')
options=('!lto' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/r-lib/ir/archive/v${pkgver}.tar.gz")

prepare() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    cargo fetch --locked
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  cargo build --release --locked
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 target/release/ir "${pkgdir}/usr/bin/ir"
  install -Dm755 target/release/rx "${pkgdir}/usr/bin/rx"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha512sums=('5d36f88835eaa73635aab2204de70f438b05dfd4db520cd2076a5859e1687224e61e0155052a18999f3b2ce9795d28b58f10caaacb4364016a70e9f58743d534')
