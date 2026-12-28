# Maintainer: novica <nnovica@gmail.com>

pkgname=raven-bin
pkgver=0.28.0 # renovate: datasource=github-releases depName=jbearak/raven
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

sha256sums_x86_64=('5c5b8ebcd430b998676d1e94085b257be2debc889fa9222e71724145f03ead61')
sha256sums_aarch64=('6c649a77e7000b4b5a97cc2374d04219aa94c36f2bd4a2f4cebda70d4a37493c')
