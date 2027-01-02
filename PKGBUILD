# Maintainer: novica <nnovica@gmail.com>

pkgname=nutriterm-bin
pkgver=1.0.2 # renovate: datasource=github-releases depName=Nutriterm/nutriterm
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

sha256sums_x86_64=('2aa4922145a4e826c81fca9395dcab92ac9bc7ccd00138437d7fda1fc56bd64d')
