# Contributor: Johannes Löthberg <johannes@kyriasis.com>
# Contributor: Robin Candau <antiz@archlinux.org>
# Contributor: Daniel Wallace <danielwallace at gtmanfred dot com>
# Contributor: Sergej Pupykin <pupykin.s+arch@gmail.com>
# Contributor: Moritz Lipp <mlq@pwmt.org>

pkgname=zathura-epub-mupdf
pkgver=2026.12.23
pkgrel=1
pkgdesc="EPUB support for Zathura (MuPDF backend) (Supports ePub, and OpenXPS)"
url="https://pwmt.org/projects/zathura-pdf-mupdf/"
arch=('x86_64')
license=('Zlib')
depends=('cairo' 'girara' 'glib2' 'libmupdf' 'zathura')
makedepends=('meson' 'ninja')
conflicts=('zathura-pdf-mupdf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/pwmt/zathura-pdf-mupdf/archive/${pkgver}.tar.gz")
sha512sums=('1ec8efdb4dac683fdb417d9dbfede75c5a33d9cb45d22252013248ce106b1ff2d7172b36b883662489958e47a2937d3311e24a68632105884a6fe298d3c2481a')

build() {
        cd "${pkgname/epub/pdf}-${pkgver}"
        arch-meson -Dpdf=disabled build
        ninja -C build
}

package() {
        cd "${pkgname/epub/pdf}-${pkgver}"
        DESTDIR="${pkgdir}" ninja -C build install
        install -Dm 664 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
