# Contributor: Johannes Löthberg <johannes@kyriasis.com>
# Contributor: Robin Candau <antiz@archlinux.org>
# Contributor: Daniel Wallace <danielwallace at gtmanfred dot com>
# Contributor: Sergej Pupykin <pupykin.s+arch@gmail.com>
# Contributor: Moritz Lipp <mlq@pwmt.org>

pkgname=zathura-epub-mupdf
pkgver=2026.12.22
pkgrel=1
pkgdesc="EPUB support for Zathura (MuPDF backend) (Supports ePub, and OpenXPS)"
url="https://pwmt.org/projects/zathura-pdf-mupdf/"
arch=('x86_64')
license=('Zlib')
depends=('cairo' 'girara' 'glib2' 'libmupdf' 'zathura')
makedepends=('meson' 'ninja')
conflicts=('zathura-pdf-mupdf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/pwmt/zathura-pdf-mupdf/archive/${pkgver}.tar.gz")
sha512sums=('5fbcdf53bf6aee800f3e6ddd794870bb5f9e9bce0a787dfd0189d9a51b670f453b217e7e4fe88e7232b57fd62f105af33c1ea17c055dfb255b6bfd3ca7cfddb0')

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
