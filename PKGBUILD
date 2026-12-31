# Maintainer: novica <nnovica@gmail.com>

pkgname=nutriterm-bin
pkgver=1.0.1 # renovate: datasource=github-releases depName=Nutriterm/nutriterm
pkgrel=1
pkgdesc="A terminal-based TUI calorie and nutrition tracker"
arch=('x86_64')
url="https://github.com/Nutriterm/nutriterm"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')
conflicts=('nutriterm')
options=('!debug')
provides_x86_64=("nutriterm=${pkgver}")
source_x86_64=("${pkgname}-${pkgver}.tar.gz::https://github.com/Nutriterm/nutriterm/releases/download/v${pkgver}/nutriterm-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")

package() {
    cd "${srcdir}/nutriterm-${pkgver}-x86_64-unknown-linux-gnu"

    install -Dm755 nutriterm "${pkgdir}/usr/bin/nutriterm"
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
        LICENSE LICENSE-APACHE LICENSING.md NOTICE THIRD_PARTY_NOTICES.md \
        THIRD_PARTY_LICENSES.txt RUST-COPYRIGHT.html
}

sha256sums_x86_64=('afdd7f9a5559c88cdc41a5c7747ca2931beeb95d65cec58b97a6b68a15edb135')
