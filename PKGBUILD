# Maintainer: novica <nnovica@gmail.com>

pkgname=ir-bin
pkgver=0.4.2 # renovate: datasource=github-releases depName=r-lib/ir
pkgrel=1
pkgdesc="Run standalone R scripts from embedded dependency metadata"
arch=('x86_64' 'aarch64')
url="https://github.com/r-lib/ir"
license=('MIT')
depends=('glibc' 'libgcc')
conflicts=('ir')
options=('!debug')
provides_x86_64=("ir=${pkgver}")
provides_aarch64=("ir=${pkgver}")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/r-lib/ir/releases/download/v${pkgver}/ir-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/r-lib/ir/releases/download/v${pkgver}/ir-aarch64-unknown-linux-gnu.tar.gz")

package() {
    cd "$srcdir"/ir-*-unknown-linux-gnu

    install -Dm755 ir "$pkgdir/usr/bin/ir"
    install -Dm755 rx "$pkgdir/usr/bin/rx"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha256sums_x86_64=('108eb46c5cbd792490c8e857c7b3c4b7fa50bbb364ade602b8d65d249be91c95')
sha256sums_aarch64=('985c475a36ace9692c530f3fc40ef97512710d503fc6e57c176e6998bbcb1d33')
