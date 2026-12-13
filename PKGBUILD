# Maintainer: danalec
pkgname=rgx-search-bin
pkgver=0.3.2
pkgrel=2
pkgdesc="Ripgrep-compatible search inside PDFs, Office documents, archives, 3D models, LLM checkpoints, databases and e-mail (binary release)"
arch=('x86_64')
url="https://github.com/danalec/rgx"
license=('Apache-2.0')
depends=('glibc' 'gcc-libs')
source=("rgx-v${pkgver}-x86_64-linux-gnu.tar.gz::https://github.com/danalec/rgx/releases/download/rgx-v${pkgver}/rgx-v${pkgver}-x86_64-linux-gnu.tar.gz")
sha256sums=('ce38712e1edda72b18f5f4f3f2203c7ca326204e68eb7b969960571452740ca8')
provides=('rgx')
conflicts=('rgx-search-v2-bin' 'rgx-search-avx2-bin' 'rgx-search-v4-bin' 'rgx-search-znver4-bin')
options=('!strip')

package() {
    cd "${srcdir}/rgx-v${pkgver}-x86_64-linux-gnu"
    install -Dm755 rgx "${pkgdir}/usr/bin/rgx"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
    install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
    install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
