# Maintainer: Collide <three-dim-sky@foxmail.com>
# https://github.com/TD-Sky/PKGBUILDs

pkgname=jj-bond
pkgver=0.1.11
pkgrel=1
pkgdesc="jujutsu TUI"
arch=('any')
url="https://github.com/TD-Sky/jj-bond"
license=('MIT')
provides=("${pkgname}")
conflicts=("${pkgname}-bin")
depends=('jujutsu')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::$url/archive/v${pkgver}.tar.gz")
sha256sums=('59e10f25f881a6809c1673ddf9b9e699df2210a31718c2eb19510ace45351020')
options=(!strip !lto !debug)

prepare() {
    cd "${pkgname}-${pkgver}"
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
    cd "${pkgname}-${pkgver}"
    cargo build --release --frozen
}

package() {
    cd "${pkgname}-${pkgver}"

    install -Dm 755 target/release/jb -t "${pkgdir}/usr/bin"
    install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
