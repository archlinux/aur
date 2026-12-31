# Maintainer: novica <nnovica@gmail.com>

pkgname=raven-bin
pkgver=0.28.2 # renovate: datasource=github-releases depName=jbearak/raven
pkgrel=1
pkgdesc="Static analyzer for R — a language server in your editor, a checker in CI"
arch=('x86_64' 'aarch64')
url="https://github.com/jbearak/raven"
license=('GPL-3.0-only')
depends=('glibc')
conflicts=('raven')
options=('!debug')
provides_x86_64=("raven=${pkgver}")
provides_aarch64=("raven=${pkgver}")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::https://github.com/jbearak/raven/releases/download/v${pkgver}/raven-linux-x64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::https://github.com/jbearak/raven/releases/download/v${pkgver}/raven-linux-arm64.zip")

package() {
    cd "$srcdir"

    install -Dm755 raven "$pkgdir/usr/bin/raven"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}

sha256sums_x86_64=('d348729da6fdc857f714b46f7bd968bd507a9ebb8ae8efb9be5d7845f9d59617')
sha256sums_aarch64=('0640021ecb5f1dba4721079a387477dd40233bbb56d2575b6846f97e902ba862')
