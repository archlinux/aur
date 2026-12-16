# Maintainer: username227 {gfrank227 [at] gmail [dot] com}

pkgname=rhythmbox-albumartist-filter
_foldername=albumartistfilter
pkgver=1.2.1
pkgrel=1
pkgdesc="Album Artist filtering plugin for Rhythmbox"
arch=('x86_64')
url="https://github.com/username227/Rhythmbox-AlbumArtist-Filter"
license=('GPL-3.0-or-later')
depends=('rhythmbox' 'libpeas' 'python-gobject')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('5dab71263b5075284319ae8de75d1f0d1d8a84f36c24106dbe833b9409239104')

package() {
    cd "${srcdir}/Rhythmbox-AlbumArtist-Filter-${pkgver}"
    install -Dm644 ${_foldername}/${_foldername}.py -t "${pkgdir}/usr/lib/rhythmbox/plugins/${_foldername}"
    install -Dm644 ${_foldername}/${_foldername}.plugin -t "${pkgdir}/usr/lib/rhythmbox/plugins/${_foldername}"
}
