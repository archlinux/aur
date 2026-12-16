# Maintainer: username227 {gfrank227 [at] gmail [dot] com}

pkgname=rhythmbox-albumartist-filter
_foldername=albumartistfilter
pkgver=1.2.0
pkgrel=1
pkgdesc="Album Artist filtering plugin for Rhythmbox"
arch=('x86_64')
url="https://github.com/username227/Rhythmbox-AlbumArtist-Filter"
license=('GPL-3.0-or-later')
depends=('rhythmbox' 'libpeas' 'python-gobject')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('eb5b951d887bc95a6e9f490fc266c0eef3b5bfd955e81d600d8696c09827268b')

package() {
    cd "${srcdir}/Rhythmbox-AlbumArtist-Filter-${pkgver}"
    install -Dm644 ${_foldername}/${_foldername}.py -t "${pkgdir}/usr/lib/rhythmbox/plugins/${_foldername}"
    install -Dm644 ${_foldername}/${_foldername}.plugin -t "${pkgdir}/usr/lib/rhythmbox/plugins/${_foldername}"
}
